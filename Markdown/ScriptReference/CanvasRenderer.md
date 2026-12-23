---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CanvasRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CanvasRenderer.html"
source_sha256: c122f74285fd76c39234bc10972b6e8e822958f2acba9209201287a37009dbaa
---

# CanvasRenderer

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.UIModule](UnityEngine.UIModule.md)

## Declaration

```csharp

```

### Description

A component that will render to the screen after all normal rendering has completed when attached to a [Canvas](Canvas.md). Designed for GUI application.

Additional resources:[Canvas](Canvas.md).

### Properties

| Property | Description |
| --- | --- |
| [absoluteDepth](CanvasRenderer-absoluteDepth.md) | Depth of the renderer relative to the root canvas. |
| [clippingSoftness](CanvasRenderer-clippingSoftness.md) | The clipping softness to apply to the renderer. |
| [cull](CanvasRenderer-cull.md) | Indicates whether geometry emitted by this renderer is ignored. |
| [cullTransparentMesh](CanvasRenderer-cullTransparentMesh.md) | Indicates whether geometry emitted by this renderer can be ignored when the vertex color alpha is close to zero for every vertex of the mesh. |
| [hasMoved](CanvasRenderer-hasMoved.md) | True if any change has occured that would invalidate the positions of generated geometry. |
| [hasPopInstruction](CanvasRenderer-hasPopInstruction.md) | Enable 'render stack' pop draw call. |
| [hasRectClipping](CanvasRenderer-hasRectClipping.md) | True if rect clipping has been enabled on this renderer. Additional resources: CanvasRenderer.EnableRectClipping, CanvasRenderer.DisableRectClipping. |
| [materialCount](CanvasRenderer-materialCount.md) | The number of materials usable by this renderer. |
| [popMaterialCount](CanvasRenderer-popMaterialCount.md) | The number of materials usable by this renderer. Used internally for masking. |
| [relativeDepth](CanvasRenderer-relativeDepth.md) | Depth of the renderer realative to the parent canvas. |

### Public Methods

| Method | Description |
| --- | --- |
| [Clear](CanvasRenderer.Clear.md) | Remove all cached vertices. |
| [DisableRectClipping](CanvasRenderer.DisableRectClipping.md) | Disables rectangle clipping for this CanvasRenderer. |
| [EnableRectClipping](CanvasRenderer.EnableRectClipping.md) | Enables rect clipping on the CanvasRendered. Geometry outside of the specified rect will be clipped (not rendered). |
| [GetAlpha](CanvasRenderer.GetAlpha.md) | Get the current alpha of the renderer. |
| [GetColor](CanvasRenderer.GetColor.md) | Get the current color of the renderer. |
| [GetInheritedAlpha](CanvasRenderer.GetInheritedAlpha.md) | Get the final inherited alpha calculated by including all the parent alphas from included parent CanvasGroups. |
| [GetMaterial](CanvasRenderer.GetMaterial.md) | Gets the current Material assigned to the CanvasRenderer. |
| [GetMesh](CanvasRenderer.GetMesh.md) | Returns the current mesh used to render the canvas content into. |
| [GetPopMaterial](CanvasRenderer.GetPopMaterial.md) | Gets the current Material assigned to the CanvasRenderer. Used internally for masking. |
| [GetSecondaryTexture](CanvasRenderer.GetSecondaryTexture.md) | Get the secondary texture at the specifed index. |
| [GetSecondaryTextureCount](CanvasRenderer.GetSecondaryTextureCount.md) | Get the number of secondary textures usable by this renderer. |
| [GetSecondaryTextureName](CanvasRenderer.GetSecondaryTextureName.md) | Get the shader property name of the secondary texture at the specifed index. |
| [SetAlpha](CanvasRenderer.SetAlpha.md) | Set the alpha of the renderer. Will be multiplied with the UIVertex alpha and the Canvas alpha. |
| [SetAlphaTexture](CanvasRenderer.SetAlphaTexture.md) | The Alpha Texture that will be passed to the Shader under the \_AlphaTex property. |
| [SetColor](CanvasRenderer.SetColor.md) | Set the color of the renderer. Will be multiplied with the UIVertex color and the Canvas color. |
| [SetMaterial](CanvasRenderer.SetMaterial.md) | Set the material for the canvas renderer. If a texture is specified then it will be used as the 'MainTex' instead of the material's 'MainTex'. Additional resources: CanvasRenderer.materialCount, CanvasRenderer.SetTexture. |
| [SetMesh](CanvasRenderer.SetMesh.md) | Sets the Mesh used by this renderer. Note the Mesh must be read/write enabled. |
| [SetPopMaterial](CanvasRenderer.SetPopMaterial.md) | Set the material for the canvas renderer. Used internally for masking. |
| [SetSecondaryTexture](CanvasRenderer.SetSecondaryTexture.md) | Sets the secondary texture usable by this renderer at the specified index with the specified shader property name. |
| [SetSecondaryTextureCount](CanvasRenderer.SetSecondaryTextureCount.md) | Set the number of secondary textures usable by this renderer. If the size is increased then the new data is initialized with default empty values. |
| [SetTexture](CanvasRenderer.SetTexture.md) | Sets the texture used by this renderer's material. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddUIVertexStream](CanvasRenderer.AddUIVertexStream.md) | Take the Vertex stream and split it corrisponding arrays (positions, colors, uv0s, uv1s, normals and tangents). |
| [CreateUIVertexStream](CanvasRenderer.CreateUIVertexStream.md) | Convert a set of vertex components into a stream of UIVertex. |
| [SplitUIVertexStreams](CanvasRenderer.SplitUIVertexStreams.md) | Given a list of UIVertex, split the stream into it's component types. |

### Events

| Event | Description |
| --- | --- |
| [onRequestRebuild](CanvasRenderer-onRequestRebuild.md) | (Editor Only) Event that gets fired whenever the data in the CanvasRenderer gets invalidated and needs to be rebuilt. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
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
