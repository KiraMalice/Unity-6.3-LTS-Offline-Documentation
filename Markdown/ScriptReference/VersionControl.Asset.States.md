---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Asset.States.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Asset.States.html"
source_sha256: 317b3d209ca1751180b1bf1f92e5c9872fe19eadf67e3a3129018986e83abc05
---

# States

enumeration

## Declaration

```csharp

```

### Description

Describes the various version control states an asset can have.

### Properties

| Property | Description |
| --- | --- |
| [None](VersionControl.Asset.States.None.md) | The version control state is unknown. |
| [Local](VersionControl.Asset.States.Local.md) | The asset is not under version control. |
| [Synced](VersionControl.Asset.States.Synced.md) | The asset is up to date. |
| [OutOfSync](VersionControl.Asset.States.OutOfSync.md) | A newer version of the asset is available on the version control server. |
| [Missing](VersionControl.Asset.States.Missing.md) | The asset exists in version control but is missing on the local machine. |
| [CheckedOutLocal](VersionControl.Asset.States.CheckedOutLocal.md) | The asset has been checked out on the local machine. |
| [CheckedOutRemote](VersionControl.Asset.States.CheckedOutRemote.md) | The asset has been checked out on a remote machine. |
| [DeletedLocal](VersionControl.Asset.States.DeletedLocal.md) | The asset has been deleted locally. |
| [DeletedRemote](VersionControl.Asset.States.DeletedRemote.md) | The asset has been deleted on a remote machine. |
| [AddedLocal](VersionControl.Asset.States.AddedLocal.md) | The asset was locally added to version control. |
| [AddedRemote](VersionControl.Asset.States.AddedRemote.md) | Remotely this asset was added to version control. |
| [Conflicted](VersionControl.Asset.States.Conflicted.md) | There is a conflict with the asset that needs to be resolved. |
| [LockedLocal](VersionControl.Asset.States.LockedLocal.md) | The asset is locked by the local machine. |
| [LockedRemote](VersionControl.Asset.States.LockedRemote.md) | The asset is locked by a remote machine. |
| [Updating](VersionControl.Asset.States.Updating.md) | The state of the asset is currently being queried from the version control server. |
| [ReadOnly](VersionControl.Asset.States.ReadOnly.md) | The asset is read only. |
| [MetaFile](VersionControl.Asset.States.MetaFile.md) | This instance of the class actaully refers to a .meta file. |
| [MovedLocal](VersionControl.Asset.States.MovedLocal.md) | The asset has been moved locally. |
| [MovedRemote](VersionControl.Asset.States.MovedRemote.md) | The asset has been moved on a remote machine. |
| [Unversioned](VersionControl.Asset.States.Unversioned.md) | This asset is either ignored or doesn't exist in version control. |
| [Exclusive](VersionControl.Asset.States.Exclusive.md) | Only a single user can checkout this asset |
