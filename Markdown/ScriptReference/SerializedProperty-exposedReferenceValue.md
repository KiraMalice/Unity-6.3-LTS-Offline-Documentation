---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-exposedReferenceValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-exposedReferenceValue.html"
source_sha256: f15967e99c1d3932118af47e0752aa35807f9d2270976929f571fe6b9b87d3e5
---

# [SerializedProperty](SerializedProperty.md).exposedReferenceValue

## Declaration

```csharp
public Object exposedReferenceValue;
```

### Description

A reference to another Object in the Scene. This reference is resolved in the context of the SerializedObject containing the SerializedProperty.

Additional resources: [ExposedReference<T0>](ExposedReference_1.md), [SerializedPropertyType.ExposedReference](SerializedPropertyType.ExposedReference.md), [SerializedObject.context](SerializedObject-context.md).

```csharp
using UnityEngine;
using UnityEditor;

public class SerializedPropertyTest : MonoBehaviour
{
    public Object mComponent1;
    public Object mComponent2;

    void Start()
    {
        var timeline = Resources.Load("myTimeline");
        var so1 = new SerializedObject(timeline, mComponent1);
        var so2 = new SerializedObject(timeline, mComponent2);

        var theCamera = so1.FindProperty("sceneCamera").exposedReferenceValue;
        var anotherCamera = so2.FindProperty("sceneCamera").exposedReferenceValue;
    }
}
```

In this example, the same asset is loaded into two different contexts, `mComponent1` and `mComponent2`. The same object (called “sceneCamera”) in each context resolves to a different reference to a different Camera Object.
