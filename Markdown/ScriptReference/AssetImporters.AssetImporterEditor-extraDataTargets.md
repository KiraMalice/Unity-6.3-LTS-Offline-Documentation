---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor-extraDataTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor-extraDataTargets.html"
source_sha256: c795c6b8aa9644fc1a8075cf632eea541191a9c995e4c5fd21e33b1bd2f18321
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).extraDataTargets

## Declaration

```csharp
protected Object[] extraDataTargets;
```

### Description

An array of objects associated with each [Editor.targets](Editor-targets.md).

This array is only created when [extraDataType](AssetImporters.AssetImporterEditor-extraDataType.md) is provided and will always have the same size as [Editor.targets](Editor-targets.md). Each object has to be initialized inside [InitializeExtraDataInstance](AssetImporters.AssetImporterEditor.InitializeExtraDataInstance.md).
