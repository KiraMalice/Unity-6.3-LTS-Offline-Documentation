---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PushCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PushCamera.html"
source_sha256: 3ad89496374f69a6a1da3c6a9e13aa70784ae7456c34cec97122aacb085fc517
---

# [HandleUtility](HandleUtility.md).PushCamera

## Declaration

```csharp
public static void PushCamera(Camera camera);
```

### Description

Store all camera settings.

The camera settings will be added to a so-called "stack" list, where they will stay until retrieved by a call to [PopCamera](HandleUtility.PopCamera.md). The settings will be stored in the reverse of the order in which they were added, so a call to PopCamera will retrieve the most recently stored Camera data and then remove it from the stack. A subsequent call to PopCamera will then retrieve the next most recently pushed data and so on.
