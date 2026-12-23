---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.KeyDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.KeyDown.html"
source_sha256: 3ea886600f0a898f6ef9358749a1b31bc33baf4e77ff3057742891ddf9242033
---

# [EventType](EventType.md).KeyDown

## Declaration

```csharp

```

### Description

A keyboard key was pressed.

Use [Event.character](Event-character.md) to find out what has been typed. Use [Event.keyCode](Event-keyCode.md) to handle arrow, home/end or other function keys, or to find
out which physical key has been pressed.
This event is sent repeatedly depending on the end user's keyboard repeat settings.  
  
Note that key presses can come as separate events, one with valid [Event.keyCode](Event-keyCode.md), and another with valid [Event.character](Event-character.md).
In case of keyboard layouts with dead keys, multiple [Event.keyCode](Event-keyCode.md) events can generate a single [Event.character](Event-character.md) event.
