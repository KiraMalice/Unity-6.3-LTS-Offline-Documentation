---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerId-trackedPointerIdBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerId-trackedPointerIdBase.html"
source_sha256: dad26ff95f0c07eb7202cac2ddda5d296304c2cf77072dc75ba73a80b768178b
---

# [PointerId](UIElements.PointerId.md).trackedPointerIdBase

## Declaration

```csharp
public static int trackedPointerIdBase;
```

### Description

The base ID for tracked device pointers.
See for example InputSystem's [XRController](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.12/api/UnityEngine.InputSystem.XR.XRController.html).

The pointer ID for a tracked device event is a number between trackedPointerIdBase and trackedPointerIdBase + trackedPointerCount - 1.
