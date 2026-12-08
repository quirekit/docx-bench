"""LibreOffice Python macro for tools/ui/libreoffice.py; installed into the user profile's Scripts/python.

Each call reads one job from JOB (written by the driver), acts on the document named there and writes the
outcome to the job's "result" path. Jobs: open (load visible, set window, zoom and a bare view), bounds (move
the window), spell (set automatic spell checking), scroll (click the vertical scroll bar), viewdata (where the
visible area is, in twips) and close.
"""
import json
import os
import traceback

import uno
from com.sun.star.beans import PropertyValue

JOB = os.path.expanduser("~/Library/Application Support/LibreOffice/4/user/benchui-job.json")


def _pv(name, value):
    p = PropertyValue()
    p.Name, p.Value = name, value
    return p


def _find(desktop, url):
    for comp in desktop.Components:
        if getattr(comp, "URL", "") == url:
            return comp
    raise RuntimeError("document not open: " + url)


def _spell(ctx, on):
    prov = ctx.ServiceManager.createInstanceWithContext("com.sun.star.configuration.ConfigurationProvider", ctx)
    node = prov.createInstanceWithArguments("com.sun.star.configuration.ConfigurationUpdateAccess",
                                            (_pv("nodepath", "/org.openoffice.Office.Linguistic/SpellChecking"),))
    old = node.IsSpellAuto
    node.IsSpellAuto = on
    node.commitChanges()
    return old


def _vertical_bar(window, depth=0):
    """@returns The document view's vertical scroll bar: a tall, narrow child window."""
    ps = window.getPosSize()
    if ps.Width < 40 and ps.Height > 500:
        return window
    if depth < 4 and hasattr(window, "getWindows"):
        for child in window.getWindows():
            found = _vertical_bar(child, depth + 1)
            if found is not None:
                return found
    return None


def _scroll(ctx, ctrl, how):
    """Click the vertical scroll bar through the toolkit robot: "page" clicks the track at its bottom end (one
    screen down; nothing once the thumb has reached the end), "end" middle-clicks there, which moves the thumb to
    the click, so the view goes to the document end. The click is handled after the macro returns."""
    from com.sun.star.awt import MouseEvent
    bar = _vertical_bar(ctrl.ComponentWindow)
    ps = bar.getPosSize()
    ev = MouseEvent()
    ev.Source = bar
    ev.Buttons = 1 if how == "page" else 4  # left, middle
    ev.X, ev.Y, ev.ClickCount = ps.Width // 2, ps.Height - 2, 1
    robot = ctx.ServiceManager.createInstanceWithContext("com.sun.star.awt.Toolkit", ctx)
    robot.mousePress(ev)
    robot.mouseRelease(ev)


def run(*args):
    job = json.load(open(JOB, encoding="utf-8"))
    result = {"seq": job["seq"]}
    try:
        ctx = XSCRIPTCONTEXT.getComponentContext()
        desktop = XSCRIPTCONTEXT.getDesktop()
        url = uno.systemPathToFileUrl(job["path"])
        if job["op"] == "spell":
            result["spell_was"] = _spell(ctx, job["on"])
        elif job["op"] == "open":
            doc = desktop.loadComponentFromURL(url, "_blank", 0, (_pv("Hidden", False),))
            ctrl = doc.CurrentController
            frame = ctrl.Frame
            frame.LayoutManager.setVisible(False)  # toolbars and status bar
            sidebar = ctrl.getSidebar() if hasattr(ctrl, "getSidebar") else None
            if sidebar is not None:
                sidebar.setVisible(False)
            vs = ctrl.ViewSettings
            vs.ShowRulers = False
            vs.ZoomType = 3  # by value
            vs.ZoomValue = job["zoom"]
            x, y, w, h = job["bounds"]
            frame.ContainerWindow.setPosSize(x, y, w, h, 15)
            result["pages"] = ctrl.PageCount
            result["viewdata"] = ctrl.getViewData()
        else:
            doc = _find(desktop, url)
            if job["op"] == "scroll":
                _scroll(ctx, doc.CurrentController, job["how"])
            elif job["op"] == "viewdata":
                result["viewdata"] = doc.CurrentController.getViewData()
            elif job["op"] == "bounds":
                x, y, w, h = job["bounds"]
                doc.CurrentController.Frame.ContainerWindow.setPosSize(x, y, w, h, 15)
            elif job["op"] == "close":
                doc.setModified(False)
                frame = doc.getCurrentController().getFrame()
                try:
                    frame.close(True)
                except Exception:  # a vetoed close still has to leave no window behind
                    frame.dispose()
        result["ok"] = True
    except Exception:
        result["ok"] = False
        result["error"] = traceback.format_exc()[-800:]
    tmp = job["result"] + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(result, f)
    os.replace(tmp, job["result"])


g_exportedScripts = (run,)
