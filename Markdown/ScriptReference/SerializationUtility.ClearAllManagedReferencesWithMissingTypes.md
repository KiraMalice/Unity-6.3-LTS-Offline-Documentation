---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializationUtility.ClearAllManagedReferencesWithMissingTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializationUtility.ClearAllManagedReferencesWithMissingTypes.html"
source_sha256: 6f63276488bde7a204940f90c85a54d59b53cbd6ba270812d0927e7aa47358ca
---

# [SerializationUtility](SerializationUtility.md).ClearAllManagedReferencesWithMissingTypes

## Declaration

```csharp
public static bool ClearAllManagedReferencesWithMissingTypes(Object obj);
```

### Description

Removes all managed references that are missing their type.

This method removes all serialized data associated with managed reference fields that have missing types.  
  
This API is useful for removing missing type warning messages when an asset is loaded, for example if there is a reference to a class in a package that is not being used anymore.  
  
This method returns false if the object had no references with missing types.  
  
Additional resources: [ClearManagedReferenceWithMissingType](SerializationUtility.ClearManagedReferenceWithMissingType.md), [SerializeReference](SerializeReference.md).

```csharp
using System.Collections.Generic;
using System.Text;
using UnityEngine;
using UnityEditor;

public class ClearMissingTypeExample
{
    [MenuItem("Example/Clear ScriptableObject References with Missing Types")]
    static public void ClearMissingTypesOnScriptableObjects()
    {
        var report = new StringBuilder();

        var guids = AssetDatabase.FindAssets("t:ScriptableObject", new[] {"Assets"});
        foreach (string guid in guids)
        {
            var path = AssetDatabase.GUIDToAssetPath(guid);
            Object obj = AssetDatabase.LoadMainAssetAtPath(path);
            if (obj != null)
            {
                if (SerializationUtility.ClearAllManagedReferencesWithMissingTypes(obj))
                {
                    report.Append("Cleared missing types from ").Append(path).AppendLine();
                }
                else
                {
                    report.Append("No missing types to clear on ").Append(path).AppendLine();
                }
            }
        }

        Debug.Log(report.ToString());
    }
}
```
