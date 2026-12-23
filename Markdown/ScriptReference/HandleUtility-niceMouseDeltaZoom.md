---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility-niceMouseDeltaZoom.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility-niceMouseDeltaZoom.html"
source_sha256: 85b75a2322d72fc42f380c7db5a6c230a61b166629a440d1e53be00cae011353
---

# [HandleUtility](HandleUtility.md).niceMouseDeltaZoom

## Declaration

```csharp
public static float niceMouseDeltaZoom;
```

### Description

Get nice mouse delta to use for zooming (Read Only).

This will autodetect the users preference for X / Y axis dragging and give you back
a float that is measured accordingly. This also handles modifier keys correctly, i.e.
the delta is already multiplied by [acceleration](HandleUtility-acceleration.md).  
  
Additional resources: [acceleration](HandleUtility-acceleration.md), [niceMouseDelta](HandleUtility-niceMouseDelta.md).
