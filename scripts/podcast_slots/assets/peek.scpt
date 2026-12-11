on run argv
set p to item 1 of argv
set tid to item 2 of argv
set js to read (POSIX file p) as «class utf8»
tell application "Google Chrome"
  set t to missing value
  repeat with w in windows
    repeat with tb in tabs of w
      if (id of tb as text) is tid then set t to tb
    end repeat
  end repeat
  if t is missing value then return "tab missing"
  return execute t javascript js
end tell
end run
