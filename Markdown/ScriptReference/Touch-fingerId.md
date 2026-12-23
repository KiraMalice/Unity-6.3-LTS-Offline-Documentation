---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Touch-fingerId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Touch-fingerId.html"
source_sha256: a9527624b0330087f6049a9e1b10d27c08319972acf175de16485e4cbae30763
---

# [Touch](Touch.md).fingerId

## Declaration

```csharp
public int fingerId;
```

### Description

The unique index for the touch.

All current touches are reported in the [Input.touches](Input-touches.md) array or by using the [Input.GetTouch](Input.GetTouch.md) function with the equivalent array index. However, the array index is not guaranteed to be the same from one frame to the next. The `fingerId` value, however, consistently refers to the same touch across frames. This ID value is very useful when analysing gestures and is more reliable than identifying fingers by their proximity to previous position, etc.  
  
[Touch.fingerId](Touch-fingerId.md) is not the same as "first" touch, "second" touch and so on. It is merely a unique id per gesture. You cannot make any assumptions about fingerId and the number of fingers actually on screen, since virtual touches will be introduced to handle the fact that the touch structure is constant for an entire frame (while in reality the number of touches obviously might not be true, e.g. if multiple tappings occur within a single frame).
