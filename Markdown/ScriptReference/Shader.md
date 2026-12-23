---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.html"
source_sha256: 9bd6159693322f92a146f12be7fbfc7e40d989d2f196bbe6aa12235a4c194789
---

# Shader

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp

```

### Description

Shader scripts used for all rendering.

Most of the advanced rendering is controlled via [Material](Material.md) class. Shader class is mostly
used just to check whether a shader can run on the user's hardware ([isSupported](Shader-isSupported.md) property), setting up
global shader properties and keywords, and finding shaders by name ([Find](Shader.Find.md) method).  
  
Additional resources: [Material](Material.md) class, [Materials](../Manual/Materials.md), [ShaderLab documentation](../Manual/Shaders.md).

### Static Properties

| Property | Description |
| --- | --- |
| [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md) | An array containing the global shader keywords that are currently enabled. |
| [globalKeywords](Shader-globalKeywords.md) | An array containing the global shader keywords that currently exist. This includes enabled and disabled global shader keywords. |
| [globalMaximumLOD](Shader-globalMaximumLOD.md) | Shader LOD level for all shaders. |
| [globalRenderPipeline](Shader-globalRenderPipeline.md) | Render pipeline currently in use. |
| [maximumChunksOverride](Shader-maximumChunksOverride.md) | Sets the limit on the number of shader variant chunks Unity loads and keeps in memory. |

### Properties

| Property | Description |
| --- | --- |
| [isSupported](Shader-isSupported.md) | Can this shader run on the end-users graphics card? (Read Only) |
| [keywordSpace](Shader-keywordSpace.md) | The local keyword space of this shader. |
| [maximumLOD](Shader-maximumLOD.md) | Shader LOD level for this shader. |
| [passCount](Shader-passCount.md) | Returns the number of shader passes on the active SubShader. |
| [renderQueue](Shader-renderQueue.md) | The default render queue for this shader. (Read Only) |
| [subshaderCount](Shader-subshaderCount.md) | Returns the number of SubShaders in this shader. |

### Public Methods

| Method | Description |
| --- | --- |
| [FindPassTagValue](Shader.FindPassTagValue.md) | Searches for the tag specified by tagName on the shader's active SubShader and returns the value of the tag. |
| [FindPropertyIndex](Shader.FindPropertyIndex.md) | Finds the index of a shader property by its name. |
| [FindSubshaderTagValue](Shader.FindSubshaderTagValue.md) | Searches for the tag specified by tagName on the SubShader specified by subshaderIndex and returns the value of the tag. |
| [FindTextureStack](Shader.FindTextureStack.md) | Find the name of a texture stack a texture belongs too. |
| [GetDependency](Shader.GetDependency.md) | Returns the dependency shader. |
| [GetPassCountInSubshader](Shader.GetPassCountInSubshader.md) | Returns the number of passes in the given SubShader. |
| [GetPropertyAttributes](Shader.GetPropertyAttributes.md) | Returns an array of strings containing attributes of the shader property at the specified index. |
| [GetPropertyCount](Shader.GetPropertyCount.md) | Returns the number of properties in this Shader. |
| [GetPropertyDefaultFloatValue](Shader.GetPropertyDefaultFloatValue.md) | Returns the default float value of the shader property at the specified index. |
| [GetPropertyDefaultIntValue](Shader.GetPropertyDefaultIntValue.md) | Returns the default int value of the shader property at the specified index. |
| [GetPropertyDefaultVectorValue](Shader.GetPropertyDefaultVectorValue.md) | Returns the default Vector4 value of the shader property at the specified index. |
| [GetPropertyDescription](Shader.GetPropertyDescription.md) | Returns the description string of the shader property at the specified index. |
| [GetPropertyFlags](Shader.GetPropertyFlags.md) | Returns the ShaderPropertyFlags of the shader property at the specified index. |
| [GetPropertyName](Shader.GetPropertyName.md) | Returns the name of the shader property at the specified index. |
| [GetPropertyNameId](Shader.GetPropertyNameId.md) | Returns the nameId of the shader property at the specified index. |
| [GetPropertyRangeLimits](Shader.GetPropertyRangeLimits.md) | Returns the min and max limits for a Range property at the specified index. |
| [GetPropertyTextureDefaultName](Shader.GetPropertyTextureDefaultName.md) | Returns the default Texture name of a Texture shader property at the specified index. |
| [GetPropertyTextureDimension](Shader.GetPropertyTextureDimension.md) | Returns the TextureDimension of a Texture shader property at the specified index. |
| [GetPropertyType](Shader.GetPropertyType.md) | Returns the ShaderPropertyType of the property at the specified index. |

### Static Methods

| Method | Description |
| --- | --- |
| [DisableKeyword](Shader.DisableKeyword.md) | Disables a global shader keyword. |
| [EnableKeyword](Shader.EnableKeyword.md) | Enables a global shader keyword. |
| [Find](Shader.Find.md) | Finds a shader with the given name. Returns null if the shader is not found. |
| [GetGlobalColor](Shader.GetGlobalColor.md) | Gets a global color property for all shaders previously set using SetGlobalColor. |
| [GetGlobalFloat](Shader.GetGlobalFloat.md) | Gets a global float property for all shaders previously set using SetGlobalFloat. |
| [GetGlobalFloatArray](Shader.GetGlobalFloatArray.md) | Gets a global float array for all shaders previously set using SetGlobalFloatArray. |
| [GetGlobalInt](Shader.GetGlobalInt.md) | This method is deprecated. Use GetGlobalFloat or GetGlobalInteger instead. |
| [GetGlobalInteger](Shader.GetGlobalInteger.md) | Gets a global integer property for all shaders previously set using SetGlobalInteger. |
| [GetGlobalMatrix](Shader.GetGlobalMatrix.md) | Gets a global matrix property for all shaders previously set using SetGlobalMatrix. |
| [GetGlobalMatrixArray](Shader.GetGlobalMatrixArray.md) | Gets a global matrix array for all shaders previously set using SetGlobalMatrixArray. |
| [GetGlobalTexture](Shader.GetGlobalTexture.md) | Gets a global texture property for all shaders previously set using SetGlobalTexture. |
| [GetGlobalVector](Shader.GetGlobalVector.md) | Gets a global vector property for all shaders previously set using SetGlobalVector. |
| [GetGlobalVectorArray](Shader.GetGlobalVectorArray.md) | Gets a global vector array for all shaders previously set using SetGlobalVectorArray. |
| [IsKeywordEnabled](Shader.IsKeywordEnabled.md) | Checks whether a global shader keyword is enabled. |
| [PropertyToID](Shader.PropertyToID.md) | Gets unique identifier for a shader property name. |
| [SetGlobalBuffer](Shader.SetGlobalBuffer.md) | Sets a global buffer property for all shaders. |
| [SetGlobalColor](Shader.SetGlobalColor.md) | Sets a global color property for all shaders. |
| [SetGlobalConstantBuffer](Shader.SetGlobalConstantBuffer.md) | Sets a ComputeBuffer or GraphicsBuffer as a named constant buffer for all shader types. |
| [SetGlobalFloat](Shader.SetGlobalFloat.md) | Sets a global float property for all shaders. |
| [SetGlobalFloatArray](Shader.SetGlobalFloatArray.md) | Sets a global float array property for all shaders. |
| [SetGlobalInt](Shader.SetGlobalInt.md) | This method is deprecated. Use SetGlobalFloat or SetGlobalInteger instead. |
| [SetGlobalInteger](Shader.SetGlobalInteger.md) | Sets a global integer property for all shaders. |
| [SetGlobalMatrix](Shader.SetGlobalMatrix.md) | Sets a global matrix property for all shaders. |
| [SetGlobalMatrixArray](Shader.SetGlobalMatrixArray.md) | Sets a global matrix array property for all shaders. |
| [SetGlobalRayTracingAccelerationStructure](Shader.SetGlobalRayTracingAccelerationStructure.md) | Sets a global RayTracingAccelerationStructure property for all shaders. |
| [SetGlobalTexture](Shader.SetGlobalTexture.md) | Sets a global texture property for all shaders. |
| [SetGlobalVector](Shader.SetGlobalVector.md) | Sets a global vector property for all shaders. |
| [SetGlobalVectorArray](Shader.SetGlobalVectorArray.md) | Sets a global vector array property for all shaders. |
| [SetKeyword](Shader.SetKeyword.md) | Sets the state of a global shader keyword. |
| [WarmupAllShaders](Shader.WarmupAllShaders.md) | Prewarms all shader variants of all Shaders currently in memory. |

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
