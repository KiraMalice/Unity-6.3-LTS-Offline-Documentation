---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.html"
source_sha256: 2645ea49c618b95d06b1029d9b7646dfcc64508f008388a1c71078e1465e7bfc
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# GraphicsStateCollection

class in
UnityEngine.Experimental.Rendering

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Collection of shader variants and associated graphics states.

Use graphics state collections to record shader variants and graphics states encountered at runtime and prewarm shader variants.  
  
Each shader variant in the collection may have one or more associated graphics states. Each permutation of a shader variant and a graphics state will result in a single GPU representation of the shader being created by Unity.  
  
`GraphicsStateCollection` generally replaces the [ShaderVariantCollection](ShaderVariantCollection.md) class for prewarming shader variants. On legacy graphics APIs that do not support prewarming graphics states, [WarmUp](Experimental.Rendering.GraphicsStateCollection.WarmUp.md) will fallback to using [ShaderVariantCollection.WarmUp](ShaderVariantCollection.WarmUp.md).

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class GraphicsStateCollectionTracing : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;

    void Start()
    {
        graphicsStateCollection = new GraphicsStateCollection();
        graphicsStateCollection.BeginTrace();
    }

    void OnDestroy()
    {
        graphicsStateCollection.EndTrace();
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [completedWarmupCount](Experimental.Rendering.GraphicsStateCollection-completedWarmupCount.md) | The number of shader variant state permutations that have been warmed up. |
| [graphicsDeviceType](Experimental.Rendering.GraphicsStateCollection-graphicsDeviceType.md) | The graphics device API type the collection is intended to be used with. |
| [isTracing](Experimental.Rendering.GraphicsStateCollection-isTracing.md) | Flag indicating if the collection is actively tracing shader variants and graphics states. |
| [isWarmedUp](Experimental.Rendering.GraphicsStateCollection-isWarmedUp.md) | Flag indicating if the collection is completely warmed up. |
| [qualityLevelName](Experimental.Rendering.GraphicsStateCollection-qualityLevelName.md) | The quality level the collection is intended to be used with. |
| [runtimePlatform](Experimental.Rendering.GraphicsStateCollection-runtimePlatform.md) | The platform that the collection is intended to be used with. |
| [totalGraphicsStateCount](Experimental.Rendering.GraphicsStateCollection-totalGraphicsStateCount.md) | The total number of graphics states across all shader variants in the collection. |
| [variantCount](Experimental.Rendering.GraphicsStateCollection-variantCount.md) | The number of shader variants contained in this collection. |
| [version](Experimental.Rendering.GraphicsStateCollection-version.md) | The current version of the collection. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection-ctor.md) | Create a GraphicsStateCollection populated with contents of a file, or empty. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddGraphicsStateForVariant](Experimental.Rendering.GraphicsStateCollection.AddGraphicsStateForVariant.md) | Adds a new graphics state associated with a shader variant. |
| [AddVariant](Experimental.Rendering.GraphicsStateCollection.AddVariant.md) | Adds a new shader variant to the collection. |
| [AddVariants](Experimental.Rendering.GraphicsStateCollection.AddVariants.md) | Adds one or more new shader variants to the collection. |
| [BeginTrace](Experimental.Rendering.GraphicsStateCollection.BeginTrace.md) | Start tracing shader variants and graphics states encountered at runtime. |
| [ClearVariants](Experimental.Rendering.GraphicsStateCollection.ClearVariants.md) | Clears all shader variants and associated graphics states from the collection. |
| [ContainsVariant](Experimental.Rendering.GraphicsStateCollection.ContainsVariant.md) | Check if the specified ShaderVariant exists in the collection. |
| [CopyGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.CopyGraphicsStatesForVariant.md) | Copy all the graphics states from the source variant to the destination variant. |
| [EndTrace](Experimental.Rendering.GraphicsStateCollection.EndTrace.md) | Stop tracing shader variants and graphics states encountered at runtime. |
| [GetGraphicsStateCountForVariant](Experimental.Rendering.GraphicsStateCollection.GetGraphicsStateCountForVariant.md) | Get the number of graphics states associated with an input shader variant. |
| [GetGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.GetGraphicsStatesForVariant.md) | Populate given list with graphics states associated with an input shader variant. |
| [GetVariants](Experimental.Rendering.GraphicsStateCollection.GetVariants.md) | Populate given list with shader variants contained in the collection. |
| [LoadFromFile](Experimental.Rendering.GraphicsStateCollection.LoadFromFile.md) | Load the GraphicsStateCollection at the given path. |
| [RemoveGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.RemoveGraphicsStatesForVariant.md) | Remove all associated graphics states from an input shader variant. |
| [RemoveVariant](Experimental.Rendering.GraphicsStateCollection.RemoveVariant.md) | Remove ShaderVariant and associated graphics states from collection. |
| [SaveToFile](Experimental.Rendering.GraphicsStateCollection.SaveToFile.md) | Save GraphicsStateCollection to disk. |
| [SendToEditor](Experimental.Rendering.GraphicsStateCollection.SendToEditor.md) | Send GraphicsStateCollection to the Editor using PlayerConnection. |
| [WarmUp](Experimental.Rendering.GraphicsStateCollection.WarmUp.md) | Prewarms all shader variants in this collection using associated graphics states. |
| [WarmUpProgressively](Experimental.Rendering.GraphicsStateCollection.WarmUpProgressively.md) | Prewarms the given number of shader variant state permutations using associated graphics states. |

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
