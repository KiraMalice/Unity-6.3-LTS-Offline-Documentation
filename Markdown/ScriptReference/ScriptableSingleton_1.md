---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableSingleton_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableSingleton_1.html"
source_sha256: f435b20cf61543385282089a0903f1c4bf6ed336b1c2d26f2a0be1bbc2b472ef
---

# ScriptableSingleton<T0>

class in
UnityEditor

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

Generic class for storing Editor state.

The ScriptableSingleton generic class allows you to create 'Manager' type classes in the Unity Editor. In classes that derive from ScriptableSingleton, serializable data you add survives assembly reloading in the Editor. Also, if the class uses the [FilePathAttribute](FilePathAttribute.md), the serializable data persists between sessions of Unity.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

[FilePath("SomeSubFolder/StateFile.foo", FilePathAttribute.Location.PreferencesFolder)]
public class MySingleton : ScriptableSingleton<MySingleton>
{
    [SerializeField]
    float m_Number = 42;

    [SerializeField]
    List<string> m_Strings = new List<string>();

    public void Modify()
    {
        m_Number *= 2;
        m_Strings.Add("Foo" + m_Number);

        Save(true);
        Debug.Log("Saved to: " + GetFilePath());
    }

    public void Log()
    {
        Debug.Log("MySingleton state: " + JsonUtility.ToJson(this, true));
    }
}


static class MySingletonMenuItems
{
    [MenuItem("SingletonTest/Log")]
    static void LogMySingletonState()
    {
        MySingleton.instance.Log();
    }

    [MenuItem("SingletonTest/Modify")]
    static void ModifyMySingletonState()
    {
        MySingleton.instance.Modify();
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [instance](ScriptableSingleton_1-instance.md) | Gets the instance of the Singleton. Unity creates the Singleton instance when this property is accessed for the first time. If you use the FilePathAttribute, then Unity loads the data on the first access as well. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Save](ScriptableSingleton_1.Save.md) | Saves the current state of the ScriptableSingleton. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetFilePath](ScriptableSingleton_1.GetFilePath.md) | Get the file path where this ScriptableSingleton is saved to. |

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
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
