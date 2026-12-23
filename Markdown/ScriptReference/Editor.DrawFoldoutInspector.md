---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.DrawFoldoutInspector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.DrawFoldoutInspector.html"
source_sha256: 320b75ccc1873ac33c300af7676aa910bf7df22d1f0c3c116d63db41f2c9ea21
---

# [Editor](Editor.md).DrawFoldoutInspector

## Declaration

```csharp
public static void DrawFoldoutInspector(Object target,
ref Editor editor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The object to display the Inspector for. |
| editor | The reference to a variable of type [Editor](Editor.md). |

### Description

Draws the inspector GUI with a foldout header for `target`.

Unity tracks the fold status for each different object type. Unity caches the created Editor object in the `editor` variable, eliminating the need to create it repeatedly. Make sure to destroy the Editor object using [Object.DestroyImmediate](Object.DestroyImmediate.md) after you have finished using it.
