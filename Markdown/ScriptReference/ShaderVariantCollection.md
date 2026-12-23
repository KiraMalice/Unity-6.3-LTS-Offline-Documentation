---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderVariantCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderVariantCollection.html"
source_sha256: c5f8c096afd649b2034b8a2de97b3fd08983667139cca25f17ea9e2353fb391b
---

# ShaderVariantCollection

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

ShaderVariantCollection records which shader variants are actually used in each shader.

This is used for shader preloading ("warmup"), so that a game can make sure "actually required"
shader variants are loaded at startup (or level load time), to avoid shader compilation related hiccups later on in the game.  
  
In Unity, many shaders internally have multiple "variants", to account for different light modes, lightmaps, shadows and so on. These variants are identified by a shader pass type, and a set of shader keywords. See [ShaderVariant](ShaderVariantCollection.ShaderVariant.md).  
  
Typical use of ShaderVariantCollection is to record the shader variants used during a play session from the editor (under Graphics Settings), save them out as an asset, and add to the list of preloaded shaders (again in Graphics Settings). Additionally, you could call [WarmUp](ShaderVariantCollection.WarmUp.md) on a ShaderVariantCollection object manually.  
  
ShaderVariantCollection generally replaces the old [Shader.WarmupAllShaders](Shader.WarmupAllShaders.md) function.

### Properties

| Property | Description |
| --- | --- |
| [isWarmedUp](ShaderVariantCollection-isWarmedUp.md) | Is this ShaderVariantCollection already warmed up? (Read Only) |
| [shaderCount](ShaderVariantCollection-shaderCount.md) | Number of shaders in this collection (Read Only). |
| [variantCount](ShaderVariantCollection-variantCount.md) | Number of total variants in this collection (Read Only). |
| [warmedUpVariantCount](ShaderVariantCollection-warmedUpVariantCount.md) | Number of total variants in this collection that are already warmed up (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShaderVariantCollection](ShaderVariantCollection-ctor.md) | Create a new empty shader variant collection. |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](ShaderVariantCollection.Add.md) | Adds a new shader variant to the collection. |
| [Clear](ShaderVariantCollection.Clear.md) | Remove all shader variants from the collection. |
| [Contains](ShaderVariantCollection.Contains.md) | Checks if a shader variant is in the collection. |
| [Remove](ShaderVariantCollection.Remove.md) | Removes shader variant from the collection. |
| [WarmUp](ShaderVariantCollection.WarmUp.md) | Prewarms all shader variants in this shader variant collection. |
| [WarmUpProgressively](ShaderVariantCollection.WarmUpProgressively.md) | Prewarms the given number of shader variants in this shader variant collection. |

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
