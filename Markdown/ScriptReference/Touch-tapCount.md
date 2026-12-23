---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Touch-tapCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Touch-tapCount.html"
source_sha256: 99816299fa00a3eac14c1fc3d94fb17c34f2eed347bf5c98577cb4a6c018e562
---

# [Touch](Touch.md).tapCount

## Declaration

```csharp
public int tapCount;
```

### Description

Number of consecutive taps that the touch is part of.

The value is 1 for a single tap. Each additional tap that occurs within a short time and distance of the previous tap increases the value by 1, so a double tap reports a value of 2. Use this property to detect double taps and other multi-tap gestures at a particular position.  
  
In some circumstances, the device might incorrectly register two fingers tapped alternately as a single finger tapping and simultaneously moving.
