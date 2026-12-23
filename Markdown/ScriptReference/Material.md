---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.html"
source_sha256: 7f0efcaf03f1caef569beb6cbeea3f0c6a7b14f05a1c24658af337dd070d11ab
---

# Material

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp

```

### Description

The material class.

This class exposes all properties from a material, allowing you to animate them.
You can also use it to set custom shader properties that can't be accessed through
the inspector (e.g. matrices).  
  
In order to get the material used by an object, use the [Renderer.material](Renderer-material.md) property.  
  
Additional resources: [Materials](../Manual/Materials.md), [Shaders](../Manual/Shaders.md).

### Properties

| Property | Description |
| --- | --- |
| [color](Material-color.md) | The main color property of the Material. |
| [doubleSidedGI](Material-doubleSidedGI.md) | Gets and sets whether the Double Sided Global Illumination setting is enabled for this material. |
| [enabledKeywords](Material-enabledKeywords.md) | An array containing the local shader keywords that are currently enabled for this material. |
| [enableInstancing](Material-enableInstancing.md) | Gets and sets whether GPU instancing is enabled for this material. |
| [globalIlluminationFlags](Material-globalIlluminationFlags.md) | Defines how the material should interact with lightmaps and lightprobes. |
| [isVariant](Material-isVariant.md) | Returns true if this material is a material variant. |
| [mainTexture](Material-mainTexture.md) | The main texture. |
| [mainTextureOffset](Material-mainTextureOffset.md) | Defines the UV offset for the main texture in the Material. This property adjusts the position of the texture mapping on a Mesh surface relative to its UV coordinates. |
| [mainTextureScale](Material-mainTextureScale.md) | The scale of the main texture. |
| [parent](Material-parent.md) | Parent of this material. |
| [passCount](Material-passCount.md) | How many passes are in this material (Read Only). |
| [rawRenderQueue](Material-rawRenderQueue.md) | Raw render queue of this material. |
| [renderQueue](Material-renderQueue.md) | The render queue to use as an override on this material. |
| [shader](Material-shader.md) | The shader used by the material. |
| [shaderKeywords](Material-shaderKeywords.md) | An array containing names of the local shader keywords that are currently enabled for this material. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Material](Material-ctor.md) |  |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyPropertyOverride](Material.ApplyPropertyOverride.md) | Applies an override associated with a Material Variant to a target. |
| [ComputeCRC](Material.ComputeCRC.md) | Computes a CRC hash value from the content of the material. |
| [CopyMatchingPropertiesFromMaterial](Material.CopyMatchingPropertiesFromMaterial.md) | Copies properties, keyword states and settings from mat to this material, but only if they exist in both materials. |
| [CopyPropertiesFromMaterial](Material.CopyPropertiesFromMaterial.md) | Copy properties from other material into this material. |
| [DisableKeyword](Material.DisableKeyword.md) | Disables a local shader keyword for this material. |
| [EnableKeyword](Material.EnableKeyword.md) | Enables a local shader keyword for this material. |
| [FindPass](Material.FindPass.md) | Returns the index of the pass passName. |
| [GetBuffer](Material.GetBuffer.md) | Get a named Graphics Buffer value. |
| [GetColor](Material.GetColor.md) | Get a named color value. |
| [GetColorArray](Material.GetColorArray.md) | Get a named color array. |
| [GetConstantBuffer](Material.GetConstantBuffer.md) | Get a named Constant Buffer value. |
| [GetFloat](Material.GetFloat.md) | Get a named float value. |
| [GetFloatArray](Material.GetFloatArray.md) | Get a named float array. |
| [GetInt](Material.GetInt.md) | This method is deprecated. Use GetFloat or GetInteger instead. |
| [GetInteger](Material.GetInteger.md) | Get a named integer value. If the integer property is not found an exception is thrown. |
| [GetMatrix](Material.GetMatrix.md) | Get a named matrix value from the shader. |
| [GetMatrixArray](Material.GetMatrixArray.md) | Get a named matrix array. |
| [GetPassName](Material.GetPassName.md) | Returns the name of the shader pass at index pass. |
| [GetPropertyNames](Material.GetPropertyNames.md) | Retrieves a list of the named properties in the material that match the input property type. |
| [GetShaderPassEnabled](Material.GetShaderPassEnabled.md) | Checks whether a given Shader pass is enabled on this Material. |
| [GetTag](Material.GetTag.md) | Get the value of material's shader tag. |
| [GetTexture](Material.GetTexture.md) | Get a named texture. |
| [GetTextureOffset](Material.GetTextureOffset.md) | Gets the placement offset of texture propertyName. |
| [GetTexturePropertyNameIDs](Material.GetTexturePropertyNameIDs.md) | Return the name IDs of all texture properties exposed on this material. |
| [GetTexturePropertyNames](Material.GetTexturePropertyNames.md) | Returns the names of all texture properties exposed on this material. |
| [GetTextureScale](Material.GetTextureScale.md) | Gets the placement scale of texture propertyName. |
| [GetVector](Material.GetVector.md) | Get a named vector value. |
| [GetVectorArray](Material.GetVectorArray.md) | Get a named vector array. |
| [HasBuffer](Material.HasBuffer.md) | Checks if the ShaderLab file assigned to the Material has a ComputeBuffer property with the given name. |
| [HasColor](Material.HasColor.md) | Checks if the ShaderLab file assigned to the Material has a Color property with the given name. |
| [HasConstantBuffer](Material.HasConstantBuffer.md) | Checks if the ShaderLab file assigned to the Material has a ConstantBuffer property with the given name. |
| [HasFloat](Material.HasFloat.md) | Checks if the ShaderLab file assigned to the Material has a Float property with the given name. This also works with the Float Array property. |
| [HasInt](Material.HasInt.md) | This method is deprecated. Use HasFloat or HasInteger instead. |
| [HasInteger](Material.HasInteger.md) | Checks if the ShaderLab file assigned to the Material has an Integer property with the given name. |
| [HasMatrix](Material.HasMatrix.md) | Checks if the ShaderLab file assigned to the Material has a Matrix property with the given name. This also works with the Matrix Array property. |
| [HasProperty](Material.HasProperty.md) | Checks if the ShaderLab file assigned to the Material has a property with the given name. |
| [HasTexture](Material.HasTexture.md) | Checks if the ShaderLab file assigned to the Material has a Texture property with the given name. |
| [HasVector](Material.HasVector.md) | Checks if the ShaderLab file assigned to the Material has a Vector property with the given name. This also works with the Vector Array property. |
| [IsChildOf](Material.IsChildOf.md) | Returns True if the given material is an ancestor of this Material. |
| [IsKeywordEnabled](Material.IsKeywordEnabled.md) | Checks whether a local shader keyword is enabled for this material. |
| [IsPropertyLocked](Material.IsPropertyLocked.md) | Checks whether a property is locked by this material. |
| [IsPropertyLockedByAncestor](Material.IsPropertyLockedByAncestor.md) | Checks whether a property is locked by any of ancestor of this material. |
| [IsPropertyOverriden](Material.IsPropertyOverriden.md) | Checks whether a property is overriden by this material. |
| [Lerp](Material.Lerp.md) | Interpolate properties between two materials. |
| [RevertAllPropertyOverrides](Material.RevertAllPropertyOverrides.md) | Removes all property overrides on this material. |
| [RevertPropertyOverride](Material.RevertPropertyOverride.md) | Removes the override on a property. |
| [SetBuffer](Material.SetBuffer.md) | Sets a named buffer value. |
| [SetColor](Material.SetColor.md) | Sets the value of a color- or vector-type property. |
| [SetColorArray](Material.SetColorArray.md) | Sets a color array property. |
| [SetConstantBuffer](Material.SetConstantBuffer.md) | Sets a ComputeBuffer or GraphicsBuffer as a named constant buffer for the material. |
| [SetFloat](Material.SetFloat.md) | Sets a named float value. |
| [SetFloatArray](Material.SetFloatArray.md) | Sets a float array property. |
| [SetInt](Material.SetInt.md) | This method is deprecated. Use SetFloat or SetInteger instead. |
| [SetInteger](Material.SetInteger.md) | Sets a named integer value. |
| [SetKeyword](Material.SetKeyword.md) | Sets the state of a local shader keyword for this material. |
| [SetMatrix](Material.SetMatrix.md) | Sets a named matrix for the shader. |
| [SetMatrixArray](Material.SetMatrixArray.md) | Sets a matrix array property. |
| [SetOverrideTag](Material.SetOverrideTag.md) | Sets an override tag/value on the material. |
| [SetPass](Material.SetPass.md) | Activate the given pass for rendering. |
| [SetPropertyLock](Material.SetPropertyLock.md) | Sets the lock state of a property for this material. |
| [SetShaderPassEnabled](Material.SetShaderPassEnabled.md) | Enables or disables a Shader pass on a per-Material level. |
| [SetTexture](Material.SetTexture.md) | Sets a named texture. |
| [SetTextureOffset](Material.SetTextureOffset.md) | Sets the placement offset of a given texture. The name parameter is defined in the shader. This method creates a new Material instance. |
| [SetTextureScale](Material.SetTextureScale.md) | Sets the placement scale of texture propertyName. |
| [SetVector](Material.SetVector.md) | Sets a value for a named vector in the material. |
| [SetVectorArray](Material.SetVectorArray.md) | Sets a vector array property. |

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
