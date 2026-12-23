---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.NextVisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.NextVisible.html"
source_sha256: 68733fdbe07221c5b1ecefdc6f418c4f0c1315e25a3185752f30f2fa29edc2ee
---

# [SerializedProperty](SerializedProperty.md).NextVisible

## Declaration

```csharp
public bool NextVisible(bool enterChildren);
```

### Description

Move to next visible property.

Additional resources: [Next](SerializedProperty.Next.md), [hasVisibleChildren](SerializedProperty-hasVisibleChildren.md), [isExpanded](SerializedProperty-isExpanded.md), [Reset](SerializedProperty.Reset.md), [HideInInspector](HideInInspector.md).

```csharp
using System;
using System.Text;
using UnityEngine;
using UnityEditor;

public class SerializePropertyNextVisible : ScriptableObject
{
    public bool m_SeeMe1;

    [HideInInspector]
    public bool m_HideMe1;

    [SerializeField]
    private bool m_SeeMe2;

    [HideInInspector]
    public bool m_HideMe2;

    [MenuItem("Example/SerializedProperty NextVisible Example")]
    static void TestNextOnCyclicGraph()
    {
        var scriptableObject = ScriptableObject.CreateInstance<SerializePropertyNextVisible>();
        using (var serializedObject = new SerializedObject(scriptableObject))
        {
            var serializedProperty = serializedObject.GetIterator();

            var sb = new StringBuilder();
            sb.AppendLine("Visible Properties:");

            // Move from the root to the first visible property
            bool visitChild = true;
            serializedProperty.NextVisible(visitChild);

            // Rest of scan stays at same level
            visitChild = false;
            do
            {
                // Note: some properties from the supporting Unity base objects are exposed
                // (and visible in the inspector), for example "m_Script".
                sb.AppendLine(serializedProperty.name);
            }
            while (serializedProperty.NextVisible(visitChild));

            /*Expected output
            m_Script
            m_SeeMe1
            m_SeeMe2
            */
            Debug.Log(sb.ToString());
        }
    }
}
```
