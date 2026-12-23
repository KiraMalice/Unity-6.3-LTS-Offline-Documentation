---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.html"
source_sha256: df38ef937106cc4236422dec501240673edddefacbbf7c51361e85c1eb6f8d4f
---

# Mesh

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp

```

### Description

A class that allows you to create or modify meshes.

Meshes contain vertices and multiple triangle arrays.  
  
Conceptually, all vertex data is stored in separate arrays of the same size. For example, if you have
a mesh of 100 Vertices, and want to have a position, normal and two texture coordinates
for each vertex, then the mesh should have [vertices](Mesh-vertices.md), [normals](Mesh-normals.md), [uv](Mesh-uv.md) and [uv2](Mesh-uv2.md)
arrays, each being 100 in size. Data for i-th vertex is at index "i" in each array.  
  
For every vertex there can be a vertex position, normal, tangent, color and up to 8 texture coordinates.
Texture coordinates most often are 2D data ([Vector2](Vector2.md)), but it is possible to make them
[Vector3](Vector3.md) or [Vector4](Vector4.md) if needed. This is most often used for holding arbitrary data in mesh
vertices, for special effects used in shaders. For skinned meshes, the vertex data can also
contain [boneWeights](Mesh-boneWeights.md).  
  
The mesh face data, i.e. the triangles it is made of, is simply three vertex indices for each triangle.
For example, if the mesh has 10 triangles, then the [triangles](Mesh-triangles.md) array should be 30 numbers,
with each number indicating which vertex to use. The first three elements in the triangles array are
the indices for the vertices that make up that triangle; the second three elements make up
another triangle and so on.  
  
Note that while triangle meshes are the most common use case, Unity also supports other
mesh topology types, for example Line or Point meshes. For line meshes, each line
is composed of two vertex indices and so on. See [SetIndices](Mesh.SetIndices.md) and [MeshTopology](MeshTopology.md).  
  
**Simple vs Advanced Mesh API**  
  
The Mesh class has two sets of methods for assigning data to a Mesh from script. The "simple" set of methods provide a basis for setting the indices, triangle, normals, tangents, etc. These methods include validation checks, for example to ensure that you are not passing in data that would include out-of-bounds indices. They represent the standard way to assign Mesh data from script in Unity.  
  
The "simple" methods are: [SetColors](Mesh.SetColors.md), [SetIndices](Mesh.SetIndices.md), [SetNormals](Mesh.SetNormals.md), [SetTangents](Mesh.SetTangents.md), [SetTriangles](Mesh.SetTriangles.md), [SetUVs](Mesh.SetUVs.md), [SetVertices](Mesh.SetVertices.md), [SetBoneWeights](Mesh.SetBoneWeights.md).  
  
There is also an "advanced" set of methods, which allow you to directly write to the mesh data with control over whether any checks or validation should be performed. These methods are intended for advanced use cases which require maximum performance. They are faster, but allow you to skip the checks on the data you supply. If you use these methods you must make sure that you are not supplying invalid data, because Unity will not check for you.  
  
The "advanced" methods are: [SetVertexBufferParams](Mesh.SetVertexBufferParams.md), [SetVertexBufferData](Mesh.SetVertexBufferData.md), [SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [SetIndexBufferData](Mesh.SetIndexBufferData.md), [SetSubMesh](Mesh.SetSubMesh.md), and you can use the [MeshUpdateFlags](Rendering.MeshUpdateFlags.md) to control which checks or validation are performed or omitted. Use [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) to take a read-only snapshot of Mesh data that you can use with C# Jobs and Burst, and [AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md) with [ApplyAndDisposeWritableMeshData](Mesh.ApplyAndDisposeWritableMeshData.md) to create Meshes from C# Jobs and Burst.  
  
  
  
**Manipulating meshes from a script**  
  
There are three common tasks that might want to use the Mesh API for:  
  
**1. Building a mesh from scratch**:
should always be done in the following order:  
a) Assign [vertices](Mesh-vertices.md)  
b) Assign [triangles](Mesh-triangles.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    [SerializeField] Vector3[] newVertices;
    [SerializeField] Vector2[] newUV;
    [SerializeField] int[] newTriangles;

    void Start()
    {
        // Create a new Mesh and set its data properties (vertices, UV coordinates, and triangles).
        Mesh mesh = new Mesh
        {
            vertices = newVertices,
            uv = newUV,
            triangles = newTriangles
        };

        // After updating the Mesh data, recalculate the normals. 
        // If the Mesh uses shaders with normal maps, also call RecalculateTangents for proper lighting.
        mesh.RecalculateNormals();
        
        // This assignment is temporary and will reset to the initial Mesh when exiting Play mode.
        GetComponent<MeshFilter>().mesh = mesh;
    }
}
```

**2. Modifying vertex attributes every frame**:  
a) Get vertices  
b) Modify them  
c) Assign them back to the mesh.

```csharp
using System.Collections.Generic;
using UnityEngine;

public class AnimateMesh : MonoBehaviour
{
    Mesh m_Mesh;

    readonly List<Vector3> m_InitialVertices = new List<Vector3>();
    readonly List<Vector3> m_InitialNormals = new List<Vector3>();
    readonly List<Vector3> m_AnimatedVertices = new List<Vector3>();

    // Cache the vertices and normals lists, assuming the Mesh does not change.
    void Start()
    {
        m_Mesh = GetComponent<MeshFilter>().mesh;
        m_Mesh.GetVertices(m_InitialVertices);
        m_Mesh.GetNormals(m_InitialNormals);
        m_AnimatedVertices.AddRange(m_InitialVertices);
    }

    void Update()
    {
        // Animate the vertices in the direction of the normals.
        for (var i = 0; i < m_InitialVertices.Count; i++)
            m_AnimatedVertices[i] = m_InitialVertices[i] + Mathf.Abs(Mathf.Sin(Time.time)) * m_InitialNormals[i];

        // Update the mesh with the modified vertex positions.
        m_Mesh.SetVertices(m_AnimatedVertices);
    }
}
```

**3. Continously changing the mesh triangles and vertices**:  
a) Call [Clear](Mesh.Clear.md) to start fresh  
b) Assign vertices and other attributes  
c) Assign triangle indices.  
  
It is important to call [Clear](Mesh.Clear.md) before assigning new vertices or triangles. Unity always checks the supplied triangle indices whether they don't reference out of bounds vertices.
Calling [Clear](Mesh.Clear.md) then assigning vertices then triangles makes sure you never have out of bounds data.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    [SerializeField] Vector3[] newVertices;
    [SerializeField] Vector2[] newUV;
    [SerializeField] int[] newTriangles;

    void Start()
    {
        // Extract a new Mesh instance and automatically assign it to the MeshFilter component.
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        
        // Clear the Mesh to reset its data before assigning new values.
        mesh.Clear();

        // Update the Mesh data.
        mesh.vertices = newVertices;
        mesh.uv = newUV;
        mesh.triangles = newTriangles;
        
        // After updating the Mesh data, recalculate the normals. 
        // If the Mesh uses shaders with normal maps, also call RecalculateTangents.
        mesh.RecalculateNormals();
    }
}
```

Additional resources: [MeshFilter](MeshFilter.md), [MeshRenderer](MeshRenderer.md).

### Properties

| Property | Description |
| --- | --- |
| [bindposeCount](Mesh-bindposeCount.md) | The number of bind poses in the Mesh. |
| [bindposes](Mesh-bindposes.md) | The bind poses. The bind pose at each index refers to the bone with the same index. |
| [blendShapeCount](Mesh-blendShapeCount.md) | Returns BlendShape count on this mesh. |
| [boneWeights](Mesh-boneWeights.md) | The BoneWeight for each vertex in the Mesh, which represents 4 bones per vertex. |
| [bounds](Mesh-bounds.md) | The bounding volume of the mesh that contain all vertices of the mesh. |
| [colors](Mesh-colors.md) | Vertex colors of the Mesh. |
| [colors32](Mesh-colors32.md) | Vertex colors of the Mesh. |
| [indexBufferTarget](Mesh-indexBufferTarget.md) | The intended target usage of the Mesh GPU index buffer. |
| [indexFormat](Mesh-indexFormat.md) | Format of the mesh index buffer data. |
| [isReadable](Mesh-isReadable.md) | Returns true if the Mesh is read/write enabled, or false if it is not. |
| [lodCount](Mesh-lodCount.md) | The number of LOD levels in this mesh. |
| [lodSelectionCurve](Mesh-lodSelectionCurve.md) | This struct represents the parameters that Unity uses to calculate which Mesh LOD level to select. It contains the lodBias and lodSlope properties, which scale logarithmically using screen space pixel area. |
| [normals](Mesh-normals.md) | An array of vectors that defines the surface orientation at each vertex of the mesh. |
| [skinWeightBufferLayout](Mesh-skinWeightBufferLayout.md) | The dimension of data in the bone weight buffer. |
| [subMeshCount](Mesh-subMeshCount.md) | The number of sub-meshes inside the Mesh object. |
| [tangents](Mesh-tangents.md) | The tangents of the Mesh. |
| [triangles](Mesh-triangles.md) | An array containing all triangles in the Mesh. |
| [uv](Mesh-uv.md) | The texture coordinates (UVs) in the first channel. |
| [uv2](Mesh-uv2.md) | The texture coordinates (UVs) in the second channel. |
| [uv3](Mesh-uv3.md) | The texture coordinates (UVs) in the third channel. |
| [uv4](Mesh-uv4.md) | The texture coordinates (UVs) in the fourth channel. |
| [uv5](Mesh-uv5.md) | The texture coordinates (UVs) in the fifth channel. |
| [uv6](Mesh-uv6.md) | The texture coordinates (UVs) in the sixth channel. |
| [uv7](Mesh-uv7.md) | The texture coordinates (UVs) in the seventh channel. |
| [uv8](Mesh-uv8.md) | The texture coordinates (UVs) in the eighth channel. |
| [vertexAttributeCount](Mesh-vertexAttributeCount.md) | Returns the number of vertex attributes that the mesh has. (Read Only) |
| [vertexBufferCount](Mesh-vertexBufferCount.md) | Gets the number of vertex buffers present in the Mesh. (Read Only) |
| [vertexBufferTarget](Mesh-vertexBufferTarget.md) | The intended target usage of the Mesh GPU vertex buffer. |
| [vertexCount](Mesh-vertexCount.md) | Returns the number of vertices in the Mesh (Read Only). |
| [vertices](Mesh-vertices.md) | Returns a copy of the vertex positions or assigns a new vertex positions array. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Mesh](Mesh-ctor.md) | Creates a new, empty Mesh object that can be dynamically built or modified through script. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddBlendShapeFrame](Mesh.AddBlendShapeFrame.md) | Adds a new blend shape frame. |
| [Clear](Mesh.Clear.md) | Clears all vertex data and all triangle indices. |
| [ClearBlendShapes](Mesh.ClearBlendShapes.md) | Clears all blend shapes from Mesh. |
| [CombineMeshes](Mesh.CombineMeshes.md) | Combines several Meshes into this Mesh. |
| [GetAllBoneWeights](Mesh.GetAllBoneWeights.md) | Gets the bone weights for the Mesh. |
| [GetBaseVertex](Mesh.GetBaseVertex.md) | Gets the base vertex index of the given sub-mesh. |
| [GetBindposes](Mesh.GetBindposes.md) | Obtains the bind pose matrices used in skinning calculations. |
| [GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md) | Retrieves a GraphicsBuffer that provides direct read and write access to GPU blend shape vertex data. |
| [GetBlendShapeBufferRange](Mesh.GetBlendShapeBufferRange.md) | Get the location of blend shape vertex data for a given blend shape. |
| [GetBlendShapeFrameCount](Mesh.GetBlendShapeFrameCount.md) | Returns the frame count for a blend shape. |
| [GetBlendShapeFrameVertices](Mesh.GetBlendShapeFrameVertices.md) | Retreives deltaVertices, deltaNormals and deltaTangents of a blend shape frame. |
| [GetBlendShapeFrameWeight](Mesh.GetBlendShapeFrameWeight.md) | Returns the weight of a blend shape frame. |
| [GetBlendShapeIndex](Mesh.GetBlendShapeIndex.md) | Gets the index of a blend shape by given name. |
| [GetBlendShapeName](Mesh.GetBlendShapeName.md) | Returns name of BlendShape by given index. |
| [GetBonesPerVertex](Mesh.GetBonesPerVertex.md) | The number of non-zero bone weights for each vertex. |
| [GetBoneWeightBuffer](Mesh.GetBoneWeightBuffer.md) | Retrieves a GraphicsBuffer that provides direct read and write access to GPU bone weight data. |
| [GetBoneWeights](Mesh.GetBoneWeights.md) | Gets the bone weights for the Mesh. |
| [GetColors](Mesh.GetColors.md) | Gets the vertex colors of the Mesh. |
| [GetIndexBuffer](Mesh.GetIndexBuffer.md) | Retrieves a GraphicsBuffer to the GPU index buffer. |
| [GetIndexCount](Mesh.GetIndexCount.md) | Gets the index count of the given sub-mesh. If the mesh contains Mesh LODs, the index count of LOD0. |
| [GetIndexStart](Mesh.GetIndexStart.md) | Gets the starting index location within the Mesh's index buffer, for the given sub-mesh. |
| [GetIndices](Mesh.GetIndices.md) | Fetches the index list for the specified sub-mesh. |
| [GetLod](Mesh.GetLod.md) | Gets a Mesh LOD range (index start and index count) for a given Mesh LOD. |
| [GetLods](Mesh.GetLods.md) | Gets an array containing the Mesh LOD ranges (index start and index count) for a given Mesh LOD. |
| [GetNativeIndexBufferPtr](Mesh.GetNativeIndexBufferPtr.md) | Retrieves a native (underlying graphics API) pointer to the index buffer. |
| [GetNativeVertexBufferPtr](Mesh.GetNativeVertexBufferPtr.md) | Retrieves a native (underlying graphics API) pointer to the vertex buffer. |
| [GetNormals](Mesh.GetNormals.md) | Gets the vertex normals of the Mesh. |
| [GetSubMesh](Mesh.GetSubMesh.md) | Get information about a sub-mesh of the Mesh. |
| [GetTangents](Mesh.GetTangents.md) | Gets the tangents of the Mesh. |
| [GetTopology](Mesh.GetTopology.md) | Retrieves the topology type of the specified submesh in the Mesh. |
| [GetTriangles](Mesh.GetTriangles.md) | Fetches the triangle list for the specified sub-mesh on this object. |
| [GetUVDistributionMetric](Mesh.GetUVDistributionMetric.md) | The UV distribution metric can be used to calculate the desired mipmap level based on the position of the camera. |
| [GetUVs](Mesh.GetUVs.md) | Gets the texture coordinates (UVs) stored in a given channel. |
| [GetVertexAttribute](Mesh.GetVertexAttribute.md) | Returns information about a vertex attribute based on its index. |
| [GetVertexAttributeDimension](Mesh.GetVertexAttributeDimension.md) | Get dimension of a specific vertex data attribute on this Mesh. |
| [GetVertexAttributeFormat](Mesh.GetVertexAttributeFormat.md) | Get format of a specific vertex data attribute on this Mesh. |
| [GetVertexAttributeOffset](Mesh.GetVertexAttributeOffset.md) | Get offset within a vertex buffer stream of a specific vertex data attribute on this Mesh. |
| [GetVertexAttributes](Mesh.GetVertexAttributes.md) | Get information about vertex attributes of a Mesh. |
| [GetVertexAttributeStream](Mesh.GetVertexAttributeStream.md) | Gets the vertex buffer stream index of a specific vertex data attribute on this Mesh. |
| [GetVertexBuffer](Mesh.GetVertexBuffer.md) | Retrieves a GraphicsBuffer that provides direct acces to the GPU vertex buffer. |
| [GetVertexBufferStride](Mesh.GetVertexBufferStride.md) | Get vertex buffer stream stride in bytes. |
| [GetVertices](Mesh.GetVertices.md) | Gets the vertex positions of the Mesh. |
| [HasVertexAttribute](Mesh.HasVertexAttribute.md) | Checks if a specific vertex data attribute exists on this Mesh. |
| [MarkDynamic](Mesh.MarkDynamic.md) | Hints that the Mesh geometry data will be updated frequently, optimizing GPU buffer strategies for potentially faster data updates. |
| [MarkModified](Mesh.MarkModified.md) | Notify Renderer components of mesh geometry change. |
| [Optimize](Mesh.Optimize.md) | Optimizes the Mesh data to improve rendering performance. |
| [OptimizeIndexBuffers](Mesh.OptimizeIndexBuffers.md) | Optimizes the geometry of the Mesh to improve rendering performance. |
| [OptimizeReorderVertexBuffer](Mesh.OptimizeReorderVertexBuffer.md) | Optimizes the vertices of the Mesh to improve rendering performance. |
| [RecalculateBounds](Mesh.RecalculateBounds.md) | Recalculate the bounding volume of the Mesh and all of its sub-meshes with the vertex data. |
| [RecalculateNormals](Mesh.RecalculateNormals.md) | Recalculates the normals of the Mesh from the triangles and vertices. |
| [RecalculateTangents](Mesh.RecalculateTangents.md) | Recalculates the tangents of the Mesh from the normals and texture coordinates. |
| [RecalculateUVDistributionMetric](Mesh.RecalculateUVDistributionMetric.md) | Recalculates the UV distribution metric of the Mesh from the vertices and uv coordinates. |
| [RecalculateUVDistributionMetrics](Mesh.RecalculateUVDistributionMetrics.md) | Recalculates the UV distribution metrics of the Mesh from the vertices and uv coordinates. |
| [SetBindposes](Mesh.SetBindposes.md) | Sets the bind poses of the Mesh. |
| [SetBoneWeights](Mesh.SetBoneWeights.md) | Sets the bone weights for the Mesh. |
| [SetColors](Mesh.SetColors.md) | Set the per-vertex colors of the Mesh. |
| [SetIndexBufferData](Mesh.SetIndexBufferData.md) | Sets the data of the index buffer of the Mesh. |
| [SetIndexBufferParams](Mesh.SetIndexBufferParams.md) | Sets the index buffer size and format. |
| [SetIndices](Mesh.SetIndices.md) | Sets the index buffer for the sub-mesh. |
| [SetLod](Mesh.SetLod.md) | Sets a Mesh LOD range (index start and index count) for a given sub-mesh and level of detail. |
| [SetLods](Mesh.SetLods.md) | Sets the Mesh LOD ranges (index start and index count) for a given sub-mesh with an array. |
| [SetNormals](Mesh.SetNormals.md) | Set the normals of the Mesh. |
| [SetSubMesh](Mesh.SetSubMesh.md) | Sets the information about a sub-mesh of the Mesh. |
| [SetSubMeshes](Mesh.SetSubMeshes.md) | Sets information defining all sub-meshes in this Mesh, replacing any existing sub-meshes. |
| [SetTangents](Mesh.SetTangents.md) | Set the tangents of the Mesh. |
| [SetTriangles](Mesh.SetTriangles.md) | Sets the triangle list for the sub-mesh. |
| [SetUVs](Mesh.SetUVs.md) | Sets the texture coordinates (UVs) stored in a given channel. |
| [SetVertexBufferData](Mesh.SetVertexBufferData.md) | Sets the data within a specific vertex buffer stream, copying elements from a source container to a destination range within the Mesh's buffer. |
| [SetVertexBufferParams](Mesh.SetVertexBufferParams.md) | Sets the vertex buffer size and layout. |
| [SetVertices](Mesh.SetVertices.md) | Assigns a new vertex positions array. |
| [UploadMeshData](Mesh.UploadMeshData.md) | Upload previously done Mesh modifications to the graphics API. |

### Static Methods

| Method | Description |
| --- | --- |
| [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) | Gets a snapshot of Mesh data for read-only access. |
| [AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md) | Allocates data structures for Mesh creation using C# Jobs. |
| [ApplyAndDisposeWritableMeshData](Mesh.ApplyAndDisposeWritableMeshData.md) | Applies data defined in MeshData structs to Mesh objects. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
