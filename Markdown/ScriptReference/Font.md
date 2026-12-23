---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font.html"
source_sha256: d5b39f4a43c709802ba8ce573a93b42272cb22a478d4f88ce97826e1e482e8a5
---

# Font

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.TextRenderingModule](UnityEngine.TextRenderingModule.md)

## Declaration

```csharp

```

### Description

Script interface for [font assets](../Manual/class-Font.md).

You can use this class to dynamically switch fonts on Text Meshes.  
  
Additional resources: [TextMesh](TextMesh.md).

### Properties

| Property | Description |
| --- | --- |
| [ascent](Font-ascent.md) | The ascent of the font. |
| [characterInfo](Font-characterInfo.md) | Access an array of all characters contained in the font texture. |
| [dynamic](Font-dynamic.md) | Is the font a dynamic font. |
| [fontSize](Font-fontSize.md) | The default size of the font. |
| [lineHeight](Font-lineHeight.md) | The line height of the font. |
| [material](Font-material.md) | The material used for the font display. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Font](Font-ctor.md) | Create a new Font. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCharacterInfo](Font.GetCharacterInfo.md) | Get rendering info for a specific character. |
| [HasCharacter](Font.HasCharacter.md) | Does this font have a specific character? |
| [RequestCharactersInTexture](Font.RequestCharactersInTexture.md) | Request characters to be added to the font texture (dynamic fonts only). |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateDynamicFontFromOSFont](Font.CreateDynamicFontFromOSFont.md) | Creates a Font object which lets you render a font installed on the user machine. |
| [GetMaxVertsForString](Font.GetMaxVertsForString.md) | Returns the maximum number of verts that the text generator may return for a given string. |
| [GetOSInstalledFontNames](Font.GetOSInstalledFontNames.md) | Get names of fonts installed on the machine. |
| [GetPathsToOSFonts](Font.GetPathsToOSFonts.md) | Gets the file paths of the fonts that are installed on the operating system. |

### Events

| Event | Description |
| --- | --- |
| [textureRebuilt](Font-textureRebuilt.md) | Set a function to be called when the dynamic font texture is rebuilt. |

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
