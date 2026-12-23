---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-hasMultipleDifferentValues.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-hasMultipleDifferentValues.html"
source_sha256: dbc2264ab457d1b39cc81cdb171bd41310e1c034da14577be50e28376d931560
---

# [SerializedProperty](SerializedProperty.md).hasMultipleDifferentValues

## Declaration

```csharp
public bool hasMultipleDifferentValues;
```

### Description

Does this property represent multiple different values due to multi-object editing? (Read Only)

Returns true when there are multiple target objects, and they do not all have the same value.
Additional resources: [SerializedObject.targetObjects](SerializedObject-targetObjects.md), [SerializedObject.SetIsDifferentCacheDirty](SerializedObject.SetIsDifferentCacheDirty.md).

```csharp
using UnityEngine;
using UnityEditor;

public class SerializePropertyHasMultipleDifferentValuesExample : ScriptableObject
{
    public int m_Matching;
    public int m_Different;

    [MenuItem("Example/SerializedProperty hasMultipleDifferentValues Example")]
    static void HasMultipleDifferentValuesExample()
    {
        var instance1 = ScriptableObject.CreateInstance<SerializePropertyHasMultipleDifferentValuesExample>();
        instance1.m_Matching = 1;
        instance1.m_Different = 1;

        var instance2 = ScriptableObject.CreateInstance<SerializePropertyHasMultipleDifferentValuesExample>();
        instance2.m_Matching = 1;
        instance2.m_Different = 2;

        using (var serializedObject = new SerializedObject(new ScriptableObject[] { instance1, instance2 }))
        {
            var matchingProperty = serializedObject.FindProperty("m_Matching");
            var differentProperty = serializedObject.FindProperty("m_Different");

            // Outputs
            //m_Matching  value: 1, matching: True
            //m_Different value: 1, matching: False
            Debug.Log($"m_Matching  value: {matchingProperty.intValue}, matching: {!matchingProperty.hasMultipleDifferentValues}\n" +
                $"m_Different value: {differentProperty.intValue}, matching: {!differentProperty.hasMultipleDifferentValues}");
        }
    }
}
```
