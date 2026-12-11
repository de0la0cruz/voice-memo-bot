#!/bin/bash
# newtab.sh URL -> tab id, created in Chrome's main window (id 1819204609 if present else window 1), made active + window brought to front
osascript -e 'tell application "Google Chrome"' -e 'set w to window 1' -e 'repeat with x in windows' -e 'if (id of x) is 1819204609 then set w to x' -e 'end repeat' -e "set t to make new tab at end of tabs of w with properties {URL:\"$1\"}" -e 'set index of w to 1' -e 'set active tab index of w to (count of tabs of w)' -e 'return id of t' -e 'end tell'
