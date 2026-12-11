on run argv
  set filePath to item 1 of argv
  set wanted to item 2 of argv as text
  set js to read (POSIX file filePath) as «class utf8»
  tell application "Google Chrome"
    repeat with w in windows
      set candidate to missing value
      try
        set candidate to (first tab of w whose id is (wanted as integer))
        set confirmed to (id of candidate) as text
      on error
        set candidate to missing value
      end try
      if candidate is not missing value then return execute candidate javascript js
    end repeat
  end tell
  return "tab missing"
end run
