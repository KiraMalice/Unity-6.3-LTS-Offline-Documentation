---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.Preset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.Preset.html"
source_sha256: 7085f09926e5841f9e2426ff5330e185fe8690f312d06f7ed7e227fdfd6f8d8b
---

# Preset

class in
UnityEditor.Presets

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

A Preset contains default values for an Object.

The Preset class contains the type of the Object used to create it and a list of each serialized property/value pair of this Object.
It can be used to store informations from any serializable Object in the Editor and apply them back to this Object or any other Object of the same type.
Presets can also be saved as Assets using the .preset extension in order to.

```csharp
using UnityEditor;
using UnityEditor.Presets;
using UnityEngine;

public static class PresetUsageExample
{
    // This method uses a Preset to copy the serialized values from the source to the target and return true if the copy succeed.
    public static bool CopyObjectSerialization(Object source, Object target)
    {
        Preset preset = new Preset(source);
        return preset.ApplyTo(target);
    }

    // This method creates a Preset from a given Object and save it as an asset in the project.
    public static void CreatePresetAsset(Object source, string name)
    {
        Preset preset = new Preset(source);
        AssetDatabase.CreateAsset(preset, "Assets/" + name + ".preset");
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [excludedProperties](Presets.Preset-excludedProperties.md) | List of properties to ignore when applying the Preset to an object. |
| [PropertyModifications](Presets.Preset.PropertyModifications.md) | Returns a copy of the PropertyModification array owned by this Preset. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Preset](Presets.Preset-ctor.md) | Constructs a new Preset from a given Object. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyTo](Presets.Preset.ApplyTo.md) | Applies this Preset to the target object. |
| [CanBeAppliedTo](Presets.Preset.CanBeAppliedTo.md) | Returns true if this Preset can be applied to the target Object. |
| [DataEquals](Presets.Preset.DataEquals.md) | Determines if the target object has the same serialized values as the Preset. |
| [GetPresetType](Presets.Preset.GetPresetType.md) | Returns the PresetType of this Preset. |
| [GetTargetFullTypeName](Presets.Preset.GetTargetFullTypeName.md) | Returns a human readable string of this Preset's target fulltype, including namespace. |
| [GetTargetTypeName](Presets.Preset.GetTargetTypeName.md) | Returns a human readable string of this Preset's target type. |
| [IsValid](Presets.Preset.IsValid.md) | Returns true if the Preset type of this Preset is valid. |
| [UpdateProperties](Presets.Preset.UpdateProperties.md) | Updates this Preset's properties from the given Object's values. The given Object's type must match this Preset's type. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAllDefaultTypes](Presets.Preset.GetAllDefaultTypes.md) | Returns all the PresetType that have at least one DefaultPreset entry in the default Presets list. |
| [GetDefaultPresetsForObject](Presets.Preset.GetDefaultPresetsForObject.md) | Gets the ordered list of Presets that set its default values when applied to the target. |
| [GetDefaultPresetsForType](Presets.Preset.GetDefaultPresetsForType.md) | Gets an ordered list of DefaultPreset based on the specified PresetType. |
| [IsEditorTargetAPreset](Presets.Preset.IsEditorTargetAPreset.md) | Returns true if the given target is a temporary UnityEngine.Object instance created from inside a PresetEditor. |
| [RemoveFromDefault](Presets.Preset.RemoveFromDefault.md) | Remove the Preset type from having default values in the project. |
| [SetDefaultPresetsForType](Presets.Preset.SetDefaultPresetsForType.md) | Sets a default list of Presets with a filter for a specific PresetType. |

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
