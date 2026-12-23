---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Asset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Asset.html"
source_sha256: ae8ae7a9eb402099359b23e3de862fc4c3aa9c493c8a91a86e731c7849990e5f
---

# Asset

class in
UnityEditor.VersionControl

## Declaration

```csharp

```

### Description

This class containes information about the version control state of an asset.

### Properties

| Property | Description |
| --- | --- |
| [assetPath](VersionControl.Asset-assetPath.md) | Gets the path of the Asset relative to the project root. If the Asset is a meta file, the path to the meta file is returned. |
| [fullName](VersionControl.Asset-fullName.md) | Gets the full name of the asset including extension. |
| [isFolder](VersionControl.Asset-isFolder.md) | Returns true if the asset is a folder. |
| [isInCurrentProject](VersionControl.Asset-isInCurrentProject.md) | Returns true if the asset file exists and is in the current project. |
| [isMeta](VersionControl.Asset-isMeta.md) | Returns true if the instance of the Asset class actually refers to a .meta file. |
| [locked](VersionControl.Asset-locked.md) | Returns true if the asset is locked by the version control system. |
| [metaPath](VersionControl.Asset-metaPath.md) | Gets the path of the meta file for this Asset relative to the project root. If the Asset is a meta file, the path to the meta file is returned. |
| [name](VersionControl.Asset-name.md) | Get the name of the asset. |
| [path](VersionControl.Asset-path.md) | Gets the path of the asset. |
| [readOnly](VersionControl.Asset-readOnly.md) | Returns true is the asset is read only. |
| [state](VersionControl.Asset-state.md) | Gets the version control state of the asset. |

### Public Methods

| Method | Description |
| --- | --- |
| [Edit](VersionControl.Asset.Edit.md) | Opens the assets in an associated editor. |
| [IsOneOfStates](VersionControl.Asset.IsOneOfStates.md) | Returns true if the version control state of the assets is one of the input states. |
| [IsState](VersionControl.Asset.IsState.md) | Returns true if the version control state of the asset exactly matches the input state. |
| [Load](VersionControl.Asset.Load.md) | Loads the asset to memory. |
