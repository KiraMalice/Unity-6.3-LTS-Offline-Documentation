---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DestroyAssetObjectEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DestroyAssetObjectEventArgs.html"
source_sha256: 3810779180c4df4cb0fd999f2bceb59ed37f5e2e83ce356577c007d9cec5a902
---

# DestroyAssetObjectEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that an asset object has been destroyed. This happens for example when [Undo.DestroyObjectImmediate](Undo.DestroyObjectImmediate.md) is used with an instance of an asset (e.g. [Texture](Texture.md)). Note that this only covers destruction of asset objects in memory and not deletion of assets in the project on disk.

### Properties

| Property | Description |
| --- | --- |
| [guid](DestroyAssetObjectEventArgs-guid.md) | The GUID of the removed asset. |
| [instanceId](DestroyAssetObjectEventArgs-instanceId.md) | The instance ID of the modified asset. |
| [scene](DestroyAssetObjectEventArgs-scene.md) | The scene that contained the asset. This is usually an invalid scene unless the asset is explicitly associated in a scene (e.g. RenderSettings). |

### Constructors

| Constructor | Description |
| --- | --- |
| [DestroyAssetObjectEventArgs](DestroyAssetObjectEventArgs-ctor.md) | Constructs a new instance. |
