---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.AreImporterTargetsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.AreImporterTargetsValid.html"
source_sha256: 4cdd0b880fdd8f9ebe2690bca1a77d28126ba4c7d7965bb7f32b0b30b2c4c590
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).AreImporterTargetsValid

## Declaration

```csharp
protected bool AreImporterTargetsValid();
```

### Returns

**bool**
Returns true if all target importers are still valid. Returns false if one or more targets have been destroyed, for example because the asset was deleted or its .meta GUID changed on disk.

### Description

Determines whether every inspected importer target still exists.

An AssetImporterEditor can outlive its target importer's native object. When this happens and the editor is re-enabled, accessing [Editor.serializedObject](Editor-serializedObject.md) or other target-dependent state throws. Call this method at the start of an OnEnable override before accessing such state, and return early when it returns false.
