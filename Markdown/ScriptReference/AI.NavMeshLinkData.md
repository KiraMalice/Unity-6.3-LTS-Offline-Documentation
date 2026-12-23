---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshLinkData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshLinkData.html"
source_sha256: e433fedbb649ed740468c4d70e22e462a762a5cf736cf5c12b1f31a16c4f3952
---

# NavMeshLinkData

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

Used for runtime manipulation of links connecting polygons of the NavMesh.

A typical use case is to connect different navigation meshes. Use the [NavMesh.AddLink](AI.NavMesh.AddLink.md) method to instantiate a link with these properties in the navigation system. The [NavMesh Link](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshLink.html) component creates its runtime data in this way.

### Properties

| Property | Description |
| --- | --- |
| [agentTypeID](AI.NavMeshLinkData-agentTypeID.md) | Specifies which agent type this link is available for. |
| [area](AI.NavMeshLinkData-area.md) | Area type of the link. |
| [bidirectional](AI.NavMeshLinkData-bidirectional.md) | If true, the link can be traversed in both directions, otherwise only from start to end position. |
| [costModifier](AI.NavMeshLinkData-costModifier.md) | If positive, overrides the pathfinder cost to traverse the link. |
| [endPosition](AI.NavMeshLinkData-endPosition.md) | End position of the link. |
| [startPosition](AI.NavMeshLinkData-startPosition.md) | Start position of the link. |
| [width](AI.NavMeshLinkData-width.md) | If positive, the link will be rectangle aligned along the line from start to end. |
