---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.AssetIndexChangeSet-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.AssetIndexChangeSet-ctor.html"
source_sha256: 908675fa11b27569936a6a40b151086c0ff0d6c8e1c3469041b03455374fa1de
---

# AssetIndexChangeSet Constructor

## Declaration

```csharp
public AssetIndexChangeSet(string[] updated,
string[] removed);
```

## Declaration

```csharp
public AssetIndexChangeSet(IEnumerable<string> updated,
IEnumerable<string> removed,
IEnumerable<string> moved,
Func<string,bool> predicate);
```

## Declaration

```csharp
public AssetIndexChangeSet(IEnumerable<string> updated,
IEnumerable<string> removed,
Func<string,bool> predicate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| updated | Assets that were updated. |
| removed | Assets that were deleted. |
| moved | Existing assets that were moved. |
| predicate | Predicate used to exclude any updated, removed or moved assets from the change set. |

### Description

Create a search asset index changeset.
