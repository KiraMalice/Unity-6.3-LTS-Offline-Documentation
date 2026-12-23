---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.PingObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.PingObject.html"
source_sha256: 6215c772f593b36d629adf73a1672981488644df9aa996e41d7dfb5a202702e5
---

# [EditorGUIUtility](EditorGUIUtility.md).PingObject

## Declaration

```csharp
public static void PingObject(Object obj);
```

## Declaration

```csharp
public static void PingObject(int targetInstanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to be pinged. |

### Description

Ping an object in the Scene like clicking it in an inspector.

[PingObject](EditorGUIUtility.PingObject.md) will cause the Hierarchy to highlight the pinged object. The pinged
object does not have to be selected. For example [GameObject.Find](GameObject.Find.md) can be used
to locate an object to ping.

```csharp
// Pings the currently selected Object
using UnityEditor;
using UnityEngine;

public class PingObjectExample
{
    [MenuItem("Examples/Ping Selected")]
    static void Ping()
    {
        if (!Selection.activeObject)
        {
            Debug.Log("Select an object to ping");
            return;
        }

        EditorGUIUtility.PingObject(Selection.activeObject);
    }
}
```
