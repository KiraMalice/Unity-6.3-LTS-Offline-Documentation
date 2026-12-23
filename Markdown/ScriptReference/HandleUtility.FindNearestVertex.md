---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.FindNearestVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.FindNearestVertex.html"
source_sha256: 8a898371d4e6f9f2bc5612c50ef64fa98f98bb29d038868192d7e1a3116451ee
---

# [HandleUtility](HandleUtility.md).FindNearestVertex

## Declaration

```csharp
public static bool FindNearestVertex(Vector2 guiPoint,
out Vector3 vertex);
```

## Declaration

```csharp
public static bool FindNearestVertex(Vector2 guiPoint,
Transform[] objectsToSearch,
out Vector3 vertex);
```

## Declaration

```csharp
public static bool FindNearestVertex(Vector2 guiPoint,
Transform[] objectsToSearch,
Transform[] objectsToIgnore,
out Vector3 vertex);
```

## Declaration

```csharp
public static bool FindNearestVertex(Vector2 guiPoint,
out Vector3 vertex,
out GameObject gameObject);
```

## Declaration

```csharp
public static bool FindNearestVertex(Vector2 guiPoint,
Transform[] objectsToSearch,
out Vector3 vertex,
out GameObject gameObject);
```

## Declaration

```csharp
public static bool FindNearestVertex(Vector2 guiPoint,
Transform[] objectsToSearch,
Transform[] objectsToIgnore,
out Vector3 vertex,
out GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guiPoint | A point in GUI space. |
| vertex | The nearest vertex position to [guiPoint](HandleUtility-guiPoint.md), or a default value if no vertex is within the minimum picking distance. |
| objectsToSearch | An array of [Transform](Transform.md) to consider when picking the nearest vertex. If null, all active objects in open scenes are considered. |
| objectsToIgnore | An array of [Transform](Transform.md) to exclude from consideration when picking nearest vertex. |
| gameObject | The [GameObject](GameObject.md) that contains the nearest vertex found by this function. Null if no vertex was found. |

### Returns

**bool**
Returns true if a vertex within 50 pixels of the guiPoint was found, false if no vertex found within the minimum picking radius.

### Description

Returns the nearest vertex to a guiPoint within a maximum radius of 50 pixels.
