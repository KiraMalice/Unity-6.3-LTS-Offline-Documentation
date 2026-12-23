---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject.html"
source_sha256: 1d7eaf29f59cbbed0c78b672a1ac2c915bd288b900f2ee77da0f846df0072842
---

# SerializedObject

class in
UnityEditor

## Declaration

```csharp

```

### Description

SerializedObject and [SerializedProperty](SerializedProperty.md) are classes for editing serialized fields on [Unity objects](Object.md) in a completely generic way. These classes automatically handle dirtying individual serialized fields so they will be processed by the [Undo](Undo.md) system and styled correctly for Prefab overrides when drawn in the Inspector.

In many cases, you may create tools to modify objects in your project. For instance, the following script example creates a menu item that resets the local position of all GameObjects currently selected. Put it in a file called Example1.cs in a folder called Editor:

```csharp
using UnityEditor;
using UnityEngine;

static class Example1
{
    [MenuItem("Edit/Reset Selected Objects Position (No Undo)")]
    static void ResetPosition()
    {
        // this action will not be undoable
        foreach (var go in Selection.gameObjects)
            go.transform.localPosition = Vector3.zero;
    }
}
```

Although you can edit objects via their API points in this way, you would also have to use other editor APIs to specify which components have been dirtied so that this action would be undoable and would be detected as a change the next time the Scene is saved, and so on. In contrast, using SerializedObject handles this process automatically. The following script example has the same effect as the previous one, but is also undoable and is tracked as a change in the Scene. Put it in a file called Example2.cs in a folder called Editor:

```csharp
using System.Linq;
using UnityEditor;
using UnityEngine;

static class Example2
{
    [MenuItem("Edit/Reset Selected Objects Position")]
    static void ResetPosition()
    {
        var transforms = Selection.gameObjects.Select(go => go.transform).ToArray();
        var so = new SerializedObject(transforms);
        // you can Shift+Right Click on property names in the Inspector to see their paths
        so.FindProperty("m_LocalPosition").vector3Value = Vector3.zero;
        so.ApplyModifiedProperties();
    }
}
```

SerializedObject opens a data stream to one or more target [Unity objects](Object.md) at a time, which allows you to simultaneously edit serialized data that the objects share in common. For example, if you have several [Behaviours](Behaviour.md) of different types in the data stream, the only property they have in common may be 'm\_Enabled'.  
  
When you first create a SerializedObject instance it is up-to-date. Any changes that you make to a [SerializedProperty](SerializedProperty.md) accessed within this data stream must ultimately be flushed via the [SerializedObject.ApplyModifiedProperties](SerializedObject.ApplyModifiedProperties.md) method. If you keep a reference to a SerializedObject instance for more than one frame, you must make sure to manually call its [SerializedObject.Update](SerializedObject.Update.md) method before you read any data from it, as one or more target objects may have been modified elsewhere, such as from a separate SerializedObject stream. Respectively, note that two different SerializedObject streams with the same target objects are independent from one another and you must manually synchronize them in this fashion if one or more of them is maintained over the course of several frames.  
  
One of the most common uses of the SerializedObject and [SerializedProperty](SerializedProperty.md) classes is when creating custom [Editors](Editor.md), where using SerializedObject is the recommended approach as opposed to modifying inspected target objects directly.  
  
The following example script defines a component that animates an object’s local position using a sine function. Put it in a script called SineAnimation.cs:

```csharp
using UnityEngine;

public class SineAnimation : MonoBehaviour
{
    public Vector3 axis { get { return m_Axis; } set { m_Axis = value; } }
    [SerializeField]
    private Vector3 m_Axis = Vector3.up;

    public float period { get { return m_Period; } set { m_Period = value; } }
    [SerializeField]
    private float m_Period = 1f / Mathf.PI;

    public float amplitude { get { return m_Amplitude; } set { m_Amplitude = value; } }
    [SerializeField]
    private float m_Amplitude = 1f;

    public float phaseShift { get { return m_PhaseShift; } set { m_PhaseShift = Mathf.Clamp01(value); } }
    [SerializeField, Range(0f, 1f)]
    private float m_PhaseShift;

    void Update()
    {
        transform.localPosition = m_Axis * m_Amplitude * Mathf.Sin((Time.time + m_PhaseShift) / m_Period);
    }

    void OnValidate()
    {
        m_PhaseShift = Mathf.Clamp01(m_PhaseShift);
    }
}
```

The following example script defines a custom [Editor](Editor.md) for SineAnimation that adds a button after the default controls to randomize the sine function parameters. Put it in a file called SineAnimationEditor.cs in a folder called Editor:

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(SineAnimation)), CanEditMultipleObjects]
public class SineAnimationEditor : Editor
{
    public override void OnInspectorGUI()
    {
        base.OnInspectorGUI();
        if (GUILayout.Button("Randomize Sine Function", EditorStyles.miniButton))
        {
            serializedObject.FindProperty("m_Period").floatValue = Random.Range(0f, 10f);
            serializedObject.FindProperty("m_Amplitude").floatValue = Random.Range(0f, 10f);
            serializedObject.FindProperty("m_PhaseShift").floatValue = Random.Range(0f, 1f);
            serializedObject.ApplyModifiedProperties();
        }
    }
}
```

The [Editor](Editor.md) class has a [Editor.serializedObject](Editor-serializedObject.md) property that provides a stream to all of the inspected targets (SineAnimation components in this case), which makes it easy to support editing multiple objects at the same time. Because this SerializedObject instance persists for the lifetime of the [Editor](Editor.md) instance, the base implementation of OnInspectorGUI handles calling Update before drawing any controls, as well as calling ApplyModifiedProperties after any user interaction. As such, modifications made when pressing the button added to this inspector must all be flushed via ApplyModifiedProperties before the method exits, or they will be lost the next time the base implementation of [Editor.OnInspectorGUI](Editor.OnInspectorGUI.md) calls the [SerializedObject.Update](SerializedObject.Update.md) method on the [Editor.serializedObject](Editor-serializedObject.md) instance.  
  
Note that flushing data to a Unity object via [SerializedObject.ApplyModifiedProperties](SerializedObject.ApplyModifiedProperties.md) will not respect any data validation logic you may have in property setters associated with the serialized fields. In this example, the value of the 'm\_PhaseShift' field is clamped between 0 and 1, both in the phaseShift property setter and in the UI (via the RangeAttribute). Because users can access 'm\_PhaseShift' via [SerializedProperty](SerializedProperty.md) (as well as by editing the asset on disk) and not only via the 'phaseShift' API or the UI, it is necessary to also clamp it to the valid range in the [MonoBehaviour.OnValidate](MonoBehaviour.OnValidate.md) callback, which will sanitize the data when the [Unity object](Object.md) is loaded.  
  
Also note that although SerializedObject is designed to work with multiple targets, the value getter properties on the SerializedProperty class (e.g., [SerializedProperty.floatValue](SerializedProperty-floatValue.md), [SerializedProperty.vector3Value](SerializedProperty-vector3Value.md)) are not multi-select friendly. As such, assigning a value to them will affect all targets, but reading a value from them only returns the value associated with the first target in the list.  
  
Additional resources: [SerializedProperty](SerializedProperty.md), [SerializeField](SerializeField.md), [Editor](Editor.md), [MonoBehaviour.OnValidate](MonoBehaviour.OnValidate.md), [SerializedProperty.hasMultipleDifferentValues](SerializedProperty-hasMultipleDifferentValues.md).

### Properties

| Property | Description |
| --- | --- |
| [context](SerializedObject-context.md) | The context used to store and resolve ExposedReference types. This is set by the SerializedObject constructor. |
| [forceChildVisibility](SerializedObject-forceChildVisibility.md) | Controls the visibility of the child hidden fields. |
| [hasModifiedProperties](SerializedObject-hasModifiedProperties.md) | Is true when the SerializedObject has a modified property that has not been applied. |
| [isEditingMultipleObjects](SerializedObject-isEditingMultipleObjects.md) | Does the serialized object represents multiple objects due to multi-object editing? (Read Only) |
| [maxArraySizeForMultiEditing](SerializedObject-maxArraySizeForMultiEditing.md) | Defines the maximum size beyond which arrays cannot be edited when multiple objects are selected. |
| [targetObject](SerializedObject-targetObject.md) | The inspected object (Read Only). |
| [targetObjects](SerializedObject-targetObjects.md) | The inspected objects (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [SerializedObject](SerializedObject-ctor.md) | Create SerializedObject for inspected object. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyModifiedProperties](SerializedObject.ApplyModifiedProperties.md) | Apply property modifications. |
| [ApplyModifiedPropertiesWithoutUndo](SerializedObject.ApplyModifiedPropertiesWithoutUndo.md) | Applies property modifications without registering an undo operation. |
| [CopyFromSerializedProperty](SerializedObject.CopyFromSerializedProperty.md) | Copies a value from a SerializedProperty to the corresponding serialized property on the serialized object. |
| [CopyFromSerializedPropertyIfDifferent](SerializedObject.CopyFromSerializedPropertyIfDifferent.md) | Copies a changed value from a SerializedProperty to the corresponding serialized property on the serialized object. |
| [FindProperty](SerializedObject.FindProperty.md) | Find serialized property by name. |
| [GetIterator](SerializedObject.GetIterator.md) | Get the first serialized property. |
| [SetIsDifferentCacheDirty](SerializedObject.SetIsDifferentCacheDirty.md) | Update hasMultipleDifferentValues cache on the next /Update()/ call. |
| [Update](SerializedObject.Update.md) | Update serialized object's representation. |
| [UpdateIfRequiredOrScript](SerializedObject.UpdateIfRequiredOrScript.md) | Update serialized object's representation, only if the object has been modified since the last call to Update or if it is a script. |
