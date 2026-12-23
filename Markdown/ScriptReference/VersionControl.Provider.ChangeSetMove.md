---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.ChangeSetMove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.ChangeSetMove.html"
source_sha256: cc414c79532ce25caf0b49d4d42ef617ae08a66fbf2ee1e1da12f90aa1621c78
---

# [Provider](VersionControl.Provider.md).ChangeSetMove

## Declaration

```csharp
public static VersionControl.Task ChangeSetMove(VersionControl.AssetList assets,
VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task ChangeSetMove(VersionControl.Asset asset,
VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task ChangeSetMove(VersionControl.AssetList assets,
string changesetID);
```

## Declaration

```csharp
public static VersionControl.Task ChangeSetMove(VersionControl.Asset asset,
string changesetID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of Assets to move to changeset. |
| changeset | Changeset to move an Asset to. |
| asset | Asset to move to changeset. |
| changesetID | ChangesetID to move an Asset to. |

### Description

Move an Asset or a list of Assets from their current changeset to a new changeset.

E.g. in Perforce checked out Assets can be moved to a changeset other than the default changeset.
