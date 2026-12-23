---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.MixedValueScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.MixedValueScope.html"
source_sha256: 6cffad382c9d9ca87295b21babd11fabde66c098f140847734fef8344b3a8237
---

# MixedValueScope

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Creates a group of controls that can visually represent a mixed value.

To configure a group of controls that can show a dash (-) if selected objects have different values, add `EditorGUI.MixedValueScope` before the group and set `newMixedValue` to true.

```csharp
using UnityEditor;
using UnityEngine;

[CanEditMultipleObjects]
[CustomEditor(typeof(MixedValueComponentTest))]
public class MixedValueComponentTestEditor : Editor
{
    public override void OnInspectorGUI()
    {
        SerializedProperty serializedPropertyMyInt = serializedObject.FindProperty("MyInt");
        using (new EditorGUI.MixedValueScope(serializedPropertyMyInt.hasMultipleDifferentValues))
        {
            EditorGUI.BeginChangeCheck();
            int newValue = EditorGUILayout.IntField("My Int", serializedPropertyMyInt.intValue);
            if (EditorGUI.EndChangeCheck())
                serializedPropertyMyInt.intValue = newValue;
        }
        serializedObject.ApplyModifiedProperties();
    }
}

public class MixedValueComponentTest : MonoBehaviour
{
    public int MyInt;
}
```

Additional resources: [EditorGUI.showMixedValue](EditorGUI-showMixedValue.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUI.MixedValueScope](EditorGUI.MixedValueScope-ctor.md) | Creates a new MixedValueScope that determines the start of the group of mixed value controls. |
