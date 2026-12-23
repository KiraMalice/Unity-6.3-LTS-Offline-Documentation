---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeAssetObjectPropertiesEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeAssetObjectPropertiesEventArgs.html"
source_sha256: b2b023606d4aefb6cb074b65da23cafd85947f032ff603b6a0311c4c246e5255
---

# ChangeAssetObjectPropertiesEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that a property of an asset object in memory has changed. This happens for example when [Undo.RecordObject](Undo.RecordObject.md) is used with an instance of an asset (e.g. [Texture](Texture.md)). Note that this only covers changes to asset objects in memory and not changes to assets in the project on disk.

### Properties

| Property | Description |
| --- | --- |
| [guid](ChangeAssetObjectPropertiesEventArgs-guid.md) | The GUID of the changed asset. |
| [instanceId](ChangeAssetObjectPropertiesEventArgs-instanceId.md) | The instance ID of the modified asset. |
| [scene](ChangeAssetObjectPropertiesEventArgs-scene.md) | The Scene that contains the modified asset. This is usually an invalid scene unless the asset is explicitly associated in a scene (e.g. RenderSettings). |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeAssetObjectPropertiesEventArgs](ChangeAssetObjectPropertiesEventArgs-ctor.md) | Constructs a new instance. |
