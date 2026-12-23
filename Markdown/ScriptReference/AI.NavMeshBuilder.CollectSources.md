---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuilder.CollectSources.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuilder.CollectSources.html"
source_sha256: cb912b91641ae38bad5f210230906b732a7705745a9c30dc91f5e127bc346e85
---

# [NavMeshBuilder](AI.NavMeshBuilder.md).CollectSources

### Description

For convenience, you can create a list of build sources directly from the current geometry.

The collection can be controlled in terms of layers, type of geometry and by collecting either by hierarchy or volume.

---

## Declaration

```csharp
public static void CollectSources(Bounds includedWorldBounds,
int includedLayerMask,
AI.NavMeshCollectGeometry geometry,
int defaultArea,
List<NavMeshBuildMarkup> markups,
List<NavMeshBuildSource> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includedWorldBounds | The queried objects must overlap these bounds to be included in the results. |
| includedLayerMask | Specifies which layers are included in the query. |
| geometry | Which type of geometry to collect - e.g. physics colliders. |
| defaultArea | Area type to assign to results, unless modified by NavMeshMarkup. |
| markups | List of markups which allows finer control over how objects are collected. |
| results | List where results are stored, the list is cleared at the beginning of the call. |

### Description

Collects renderers or physics colliders, and terrains within a volume. This function might not collect some MeshColliders that are at a distance greater than 1E7 from the origin.

---

## Declaration

```csharp
public static void CollectSources(Bounds includedWorldBounds,
int includedLayerMask,
AI.NavMeshCollectGeometry geometry,
int defaultArea,
bool generateLinksByDefault,
List<NavMeshBuildMarkup> markups,
bool includeOnlyMarkedObjects,
List<NavMeshBuildSource> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includedWorldBounds | The queried objects must overlap these bounds to be included in the results. |
| includedLayerMask | Specifies which layers are included in the query. |
| geometry | Which type of geometry to collect - e.g. physics colliders. |
| defaultArea | Area type to assign to results, unless modified by NavMeshMarkup. |
| generateLinksByDefault | If true, all the source will be considered for generating links. Otherwise, only the marked sources will be considered. |
| markups | List of markups which allows finer control over how objects are collected. |
| includeOnlyMarkedObjects | Specifies if only objects with markups are collected. |
| results | List where results are stored, the list is cleared at the beginning of the call. |

### Description

Collects renderers or physics colliders, and terrains within a volume. This function might not collect some MeshColliders that are a distance greater than 1E7 from the origin.

---

## Declaration

```csharp
public static void CollectSources(Transform root,
int includedLayerMask,
AI.NavMeshCollectGeometry geometry,
int defaultArea,
List<NavMeshBuildMarkup> markups,
List<NavMeshBuildSource> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | If not null, consider only root and its children in the query; if null, includes everything loaded. |
| includedLayerMask | Specifies which layers are included in the query. |
| geometry | Which type of geometry to collect - e.g. physics colliders. |
| defaultArea | Area type to assign to results, unless modified by NavMeshMarkup. |
| markups | List of markups which allows finer control over how objects are collected. |
| results | List where results are stored, the list is cleared at the beginning of the call. |

### Description

Collects renderers or physics colliders, and terrains within a transform hierarchy.

---

## Declaration

```csharp
public static void CollectSources(Transform root,
int includedLayerMask,
AI.NavMeshCollectGeometry geometry,
int defaultArea,
bool generateLinksByDefault,
List<NavMeshBuildMarkup> markups,
bool includeOnlyMarkedObjects,
List<NavMeshBuildSource> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | If not null, consider only root and its children in the query; if null, includes everything loaded. |
| includedLayerMask | Specifies which layers are included in the query. |
| geometry | Which type of geometry to collect - e.g. physics colliders. |
| defaultArea | Area type to assign to results, unless modified by NavMeshMarkup. |
| generateLinksByDefault | If true, all the source will be considered for generating links. Otherwise, only the marked sources will be considered. |
| markups | List of markups which allows finer control over how objects are collected. |
| includeOnlyMarkedObjects | Specifies if only objects with markups are collected. |
| results | List where results are stored, the list is cleared at the beginning of the call. |

### Description

Collects renderers or physics colliders, and terrains within a transform hierarchy.
