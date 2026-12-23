---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.CollectImportedDependenciesAttribute-version.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.CollectImportedDependenciesAttribute-version.html"
source_sha256: e4a2ec162d43f3b97abeac781e011ae65250289cf2e422947d12ce981ee0a1c6
---

# [CollectImportedDependenciesAttribute](AssetImporters.CollectImportedDependenciesAttribute.md).version

## Declaration

```csharp
public uint version;
```

### Description

The version of the imported dependency getter.

Increment this version when making changes to the method. Incrementing the version triggers a re-import of the assets handled by the specified importer type.
