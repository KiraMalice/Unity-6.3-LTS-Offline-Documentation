---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.html"
source_sha256: bb473dad62b2c8cd3d9e42ba980e94adfef4ff59abd1ae3914dcf61af61920a2
---

# SerializedProperty

class in
UnityEditor

## Declaration

```csharp

```

### Description

SerializedProperty and [SerializedObject](SerializedObject.md) are classes for editing properties on objects in a completely generic way that automatically handles undo, multi-object editing and Prefab overrides.

SerializedProperty is primarily used to read or change the value of a property. It can also iterate through the properties of an object using [Next](SerializedProperty.Next.md).
Additional resources: [SerializedObject](SerializedObject.md) class, [Editor](Editor.md) class.

```csharp
using UnityEngine;
using UnityEditor;

public class MyObject : ScriptableObject
{
    public int myInt = 42;
}

public class SerializedPropertyTest : MonoBehaviour
{
    void Start()
    {
        MyObject obj = ScriptableObject.CreateInstance<MyObject>();
        SerializedObject serializedObject = new UnityEditor.SerializedObject(obj);

        SerializedProperty serializedPropertyMyInt = serializedObject.FindProperty("myInt");

        Debug.Log("myInt " + serializedPropertyMyInt.intValue);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [animationCurveValue](SerializedProperty-animationCurveValue.md) | Value of a animation curve property. |
| [arrayElementType](SerializedProperty-arrayElementType.md) | Type name of the element in an array property. (Read Only) |
| [arraySize](SerializedProperty-arraySize.md) | The number of elements in the array. |
| [boolValue](SerializedProperty-boolValue.md) | Value of a boolean property. |
| [boundsIntValue](SerializedProperty-boundsIntValue.md) | Value of bounds with integer values property. |
| [boundsValue](SerializedProperty-boundsValue.md) | Value of bounds property. |
| [boxedValue](SerializedProperty-boxedValue.md) | Value of the SerializedProperty, boxed as a System.Object. |
| [colorValue](SerializedProperty-colorValue.md) | Value of a color property. |
| [contentHash](SerializedProperty-contentHash.md) | Provides the hash value for the property. (Read Only) |
| [depth](SerializedProperty-depth.md) | Nesting depth of the property. (Read Only) |
| [displayName](SerializedProperty-displayName.md) | Nice display name of the property. (Read Only) |
| [doubleValue](SerializedProperty-doubleValue.md) | Value of a float property as a double. |
| [editable](SerializedProperty-editable.md) | Is this property editable? (Read Only) |
| [entityIdValue](SerializedProperty-entityIdValue.md) | Value of an EntityId property. |
| [enumDisplayNames](SerializedProperty-enumDisplayNames.md) | Display-friendly names of enumeration of an enum property. |
| [enumNames](SerializedProperty-enumNames.md) | Names of enumeration of an enum property. |
| [enumValueFlag](SerializedProperty-enumValueFlag.md) | Int32 representation of an enum property with Mixed Values. |
| [enumValueIndex](SerializedProperty-enumValueIndex.md) | Enum index of an enum property. |
| [exposedReferenceValue](SerializedProperty-exposedReferenceValue.md) | A reference to another Object in the Scene. This reference is resolved in the context of the SerializedObject containing the SerializedProperty. |
| [fixedBufferSize](SerializedProperty-fixedBufferSize.md) | The number of elements in the fixed buffer. (Read Only) |
| [floatValue](SerializedProperty-floatValue.md) | Value of a float property. |
| [gradientValue](SerializedProperty-gradientValue.md) | Value of a gradient property. |
| [hasChildren](SerializedProperty-hasChildren.md) | Does it have child properties? (Read Only) |
| [hash128Value](SerializedProperty-hash128Value.md) | The value of a Hash128 property. |
| [hasMultipleDifferentValues](SerializedProperty-hasMultipleDifferentValues.md) | Does this property represent multiple different values due to multi-object editing? (Read Only) |
| [hasVisibleChildren](SerializedProperty-hasVisibleChildren.md) | Does it have visible child properties? (Read Only) |
| [intValue](SerializedProperty-intValue.md) | Value of an integer property. |
| [isArray](SerializedProperty-isArray.md) | Is this property an array? (Read Only) |
| [isDefaultOverride](SerializedProperty-isDefaultOverride.md) | Allows you to check whether his property is a default override.Certain properties on Prefab instances are default overrides.See PrefabUtility.IsDefaultOverride for more information. |
| [isExpanded](SerializedProperty-isExpanded.md) | Is this property expanded in the inspector? |
| [isFixedBuffer](SerializedProperty-isFixedBuffer.md) | Is this property a fixed buffer? (Read Only) |
| [isInstantiatedPrefab](SerializedProperty-isInstantiatedPrefab.md) | Is property part of a Prefab instance? (Read Only) |
| [longValue](SerializedProperty-longValue.md) | Value of an integer property as a long. |
| [managedReferenceFieldTypename](SerializedProperty-managedReferenceFieldTypename.md) | String corresponding to the value of the managed reference field full type string. |
| [managedReferenceFullTypename](SerializedProperty-managedReferenceFullTypename.md) | String corresponding to the value of the managed reference object (dynamic) full type string. |
| [managedReferenceId](SerializedProperty-managedReferenceId.md) | Id associated with a managed reference. |
| [managedReferenceValue](SerializedProperty-managedReferenceValue.md) | The object assigned to a field with SerializeReference attribute. |
| [minArraySize](SerializedProperty-minArraySize.md) | The smallest number of elements in the array across all target objects. (Read Only) |
| [name](SerializedProperty-name.md) | Name of the property. (Read Only) |
| [numericType](SerializedProperty-numericType.md) | Return the precise type for Integer and Floating point properties. (Read Only) |
| [objectReferenceValue](SerializedProperty-objectReferenceValue.md) | Value of an object reference property. |
| [prefabOverride](SerializedProperty-prefabOverride.md) | Allows you to check whether a property's value is overriden (i.e. different to the Prefab it belongs to). |
| [propertyPath](SerializedProperty-propertyPath.md) | Full path of the property. (Read Only) |
| [propertyType](SerializedProperty-propertyType.md) | Type of this property (Read Only). |
| [quaternionValue](SerializedProperty-quaternionValue.md) | Value of a quaternion property. |
| [rectIntValue](SerializedProperty-rectIntValue.md) | Value of a rectangle with integer values property. |
| [rectValue](SerializedProperty-rectValue.md) | Value of a rectangle property. |
| [serializedObject](SerializedProperty-serializedObject.md) | SerializedObject this property belongs to (Read Only). |
| [stringValue](SerializedProperty-stringValue.md) | Value of a string property. |
| [tooltip](SerializedProperty-tooltip.md) | Tooltip of the property. (Read Only) |
| [type](SerializedProperty-type.md) | Type name of the property. (Read Only) |
| [uintValue](SerializedProperty-uintValue.md) | Value of an integer property as an unsigned int. |
| [ulongValue](SerializedProperty-ulongValue.md) | Value of an integer property as an unsigned long. |
| [vector2IntValue](SerializedProperty-vector2IntValue.md) | Value of a 2D integer vector property. |
| [vector2Value](SerializedProperty-vector2Value.md) | Value of a 2D vector property. |
| [vector3IntValue](SerializedProperty-vector3IntValue.md) | Value of a 3D integer vector property. |
| [vector3Value](SerializedProperty-vector3Value.md) | Value of a 3D vector property. |
| [vector4Value](SerializedProperty-vector4Value.md) | Value of a 4D vector property. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearArray](SerializedProperty.ClearArray.md) | Remove all elements from the array. |
| [Copy](SerializedProperty.Copy.md) | Returns a copy of the SerializedProperty iterator in its current state. |
| [CountInProperty](SerializedProperty.CountInProperty.md) | Count visible children of this property, including this property itself. |
| [CountRemaining](SerializedProperty.CountRemaining.md) | Count remaining visible properties. |
| [DeleteArrayElementAtIndex](SerializedProperty.DeleteArrayElementAtIndex.md) | Delete the element at the specified index in the array. |
| [DeleteCommand](SerializedProperty.DeleteCommand.md) | Deletes the array element referenced by the SerializedProperty. |
| [DuplicateCommand](SerializedProperty.DuplicateCommand.md) | Duplicates the array element referenced by the SerializedProperty. |
| [FindPropertyRelative](SerializedProperty.FindPropertyRelative.md) | Retrieves the SerializedProperty at a relative path to the current property. |
| [GetArrayElementAtIndex](SerializedProperty.GetArrayElementAtIndex.md) | Returns the element at the specified index in the array. |
| [GetEndProperty](SerializedProperty.GetEndProperty.md) | Retrieves the SerializedProperty that defines the end range of this property. |
| [GetEnumerator](SerializedProperty.GetEnumerator.md) | Retrieves an iterator for enumerating over the visible child properties of the current property. If the property is an array it will enumerate over the array elements. |
| [GetFixedBufferElementAtIndex](SerializedProperty.GetFixedBufferElementAtIndex.md) | Returns the element at the specified index in the fixed buffer. |
| [InsertArrayElementAtIndex](SerializedProperty.InsertArrayElementAtIndex.md) | Insert an new element at the specified index in the array. |
| [MoveArrayElement](SerializedProperty.MoveArrayElement.md) | Move an array element from srcIndex to dstIndex. |
| [Next](SerializedProperty.Next.md) | Move to next property. |
| [NextVisible](SerializedProperty.NextVisible.md) | Move to next visible property. |
| [Reset](SerializedProperty.Reset.md) | Move to first property of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [DataEquals](SerializedProperty.DataEquals.md) | Compares the data for two SerializedProperties. This method ignores paths and SerializedObjects. |
| [EqualContents](SerializedProperty.EqualContents.md) | See if contained serialized properties are equal. |
