on run argv
set tid to item 1 of argv
tell application "Google Chrome"
  repeat with w in windows
    set i to 0
    repeat with tb in tabs of w
      set i to i + 1
      if (id of tb as text) is tid then
        set active tab index of w to i
        return "activated idx " & i
      end if
    end repeat
  end repeat
end tell
return "missing"
end run
