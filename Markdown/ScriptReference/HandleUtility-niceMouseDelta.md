---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility-niceMouseDelta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility-niceMouseDelta.html"
source_sha256: fea0bfb28afd90e22064210c9bcad1ad03208a1ef53dc983ab1a945036dfade1
---

# [HandleUtility](HandleUtility.md).niceMouseDelta

## Declaration

```csharp
public static float niceMouseDelta;
```

### Description

Get nice mouse delta to use for dragging a float value (Read Only).

This will autodetect the users preference for X / Y axis dragging and give you back
a float that is measured accordingly. This also handles modifier keys correctly, i.e.
the delta is already multiplied by [acceleration](HandleUtility-acceleration.md).  
  
Additional resources: [acceleration](HandleUtility-acceleration.md), [niceMouseDeltaZoom](HandleUtility-niceMouseDeltaZoom.md).
