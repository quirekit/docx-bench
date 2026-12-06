-- osascript word.applescript <src> <dst> <docx|pdf>：在 Word 中打开 src，另存为 dst 后关闭。
-- 后台时 AppleScript 的 open 不可靠，改用 open -g 打开后按文件名轮询；其他会话也在驱动 Word，只操作本脚本打开的文档。
-- 目标路径要在 tell 块外转成 HFS 路径，否则 Word 不接受 save as；另存后文档名变为目标文件名。
on run argv
	set src to item 1 of argv
	set dst to item 2 of argv
	set fmt to item 3 of argv
	set n to do shell script "basename " & quoted form of src
	set hfsDst to (POSIX file dst) as text
	set outName to do shell script "basename " & quoted form of dst
	do shell script "open -g -a \"Microsoft Word\" " & quoted form of src
	with timeout of 300 seconds
		tell application "Microsoft Word"
			set idx to 0
			repeat 360 times
				repeat with i from 1 to count of documents
					if name of document i is n then set idx to i
				end repeat
				if idx > 0 then exit repeat
				delay 0.5
			end repeat
			if idx is 0 then error "Word 未能打开 " & n
			if fmt is "pdf" then
				save as document idx file name hfsDst file format format PDF
				close document n saving no
			else
				save as document idx file name hfsDst file format format document
				close document outName saving no
			end if
		end tell
	end timeout
end run
