---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.InitializeExtraDataInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.InitializeExtraDataInstance.html"
source_sha256: 7418cdb09db79089525e96d286982caee0459c2340748d3470c58cd581a7e1a1
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).InitializeExtraDataInstance

## Declaration

```csharp
protected void InitializeExtraDataInstance(Object extraData,
int targetIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| extraData | A ScriptableObject instance of the type provided by [AssetImporterEditor.extraDataType](AssetImporters.AssetImporterEditor-extraDataType.md). |
| targetIndex | The corresponding [Editor.targets](Editor-targets.md) index of the provided extraData. |

### Description

This method is called during the initialization process of the Editor, after Awake and before OnEnable.

If the AssetImporterEditor have the [CanEditMultipleObjects](CanEditMultipleObjects.md) attribute and more than one Importer is selected, this method will be called once for each [extraDataTargets](AssetImporters.AssetImporterEditor-extraDataTargets.md) using targetIndex to find the corresponding [Editor.targets](Editor-targets.md) Importer.  
  
Note: Assembly reloading or external changes made to the inspected file in the Editor may trigger this method outside of the initialization loop.
However, you should always reset your data in the given object when it gets called to make sure you stay up to date with the asset file.  
  
See a usage example at [AssetImporterEditor.extraDataType](AssetImporters.AssetImporterEditor-extraDataType.md).
