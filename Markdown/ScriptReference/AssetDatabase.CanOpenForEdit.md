---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.CanOpenForEdit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.CanOpenForEdit.html"
source_sha256: d94c27c59da1c1f773a709d41454a58718de6ed90a739d3bf540ee4154988985
---

# [AssetDatabase](AssetDatabase.md).CanOpenForEdit

## Declaration

```csharp
public static bool CanOpenForEdit(Object assetObject,
StatusQueryOptions statusOptions = StatusQueryOptions.UseCachedIfPossible);
```

## Declaration

```csharp
public static bool CanOpenForEdit(string assetOrMetaFilePath,
StatusQueryOptions statusOptions = StatusQueryOptions.UseCachedIfPossible);
```

## Declaration

```csharp
public static bool CanOpenForEdit(Object assetObject,
out string message,
StatusQueryOptions statusOptions = StatusQueryOptions.UseCachedIfPossible);
```

## Declaration

```csharp
public static bool CanOpenForEdit(string assetOrMetaFilePath,
out string message,
StatusQueryOptions statusOptions = StatusQueryOptions.UseCachedIfPossible);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetObject | Object representing the asset whose status you wish to query. |
| assetOrMetaFilePath | Path to the asset file or its .meta file on disk, relative to project folder. |
| message | Returns a reason for the asset not being available for edit. |
| statusOptions | Options for how the version control system should be queried. These options can effect the speed and accuracy of the query. Default is [StatusQueryOptions.UseCachedIfPossible](StatusQueryOptions.UseCachedIfPossible.md). |

### Returns

**bool**
True if the asset is considered available for edit by the selected version control system.

### Description

Query whether an Asset file can be opened for editing in version control and is not exclusively locked by another user or otherwise unavailable.

See [AssetDatabase.IsOpenForEdit](AssetDatabase.IsOpenForEdit.md) for detailed explanation.  
  
Additional resources: [StatusQueryOptions](StatusQueryOptions.md), [AssetDatabase.MakeEditable](AssetDatabase.MakeEditable.md).

---

## Declaration

```csharp
public static void CanOpenForEdit(string[] assetOrMetaFilePaths,
List<string> outNotEditablePaths,
StatusQueryOptions statusQueryOptions = StatusQueryOptions.UseCachedIfPossible);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetOrMetaFilePaths | Paths to Assets or their .meta files, relative to the project folder. |
| outNotEditablePaths | Destination list of non-editable Asset paths. |
| statusQueryOptions | Specifies how Unity should query the version control system. The default value is [StatusQueryOptions.UseCachedIfPossible](StatusQueryOptions.UseCachedIfPossible.md). |

### Description

Query which of the provided Asset files can be opened for editing in version control and are not remotely locked or otherwise unavailable.

This variant of the `CanOpenForEdit` function can query multiple Asset paths at once. It writes paths for Assets that are not 'available for edit' into the `outNotEditablePaths` list.
