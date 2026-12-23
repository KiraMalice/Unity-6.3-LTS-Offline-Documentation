---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PopCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PopCamera.html"
source_sha256: 50d57c70f7512e6533464ba100f71c182d2cb13c58f72ae69c8c92292b9a1e61
---

# [HandleUtility](HandleUtility.md).PopCamera

## Declaration

```csharp
public static void PopCamera(Camera camera);
```

### Description

Retrieve all camera settings.

A call to PopCamera will retrieve the most recently stored Camera settings added to a "stack" structure by [PushCamera](HandleUtility.PushCamera.md). This allows for easy saving and restoration of temporary camera changes.
