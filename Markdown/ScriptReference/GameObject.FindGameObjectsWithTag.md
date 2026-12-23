---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.FindGameObjectsWithTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.FindGameObjectsWithTag.html"
source_sha256: 98381a96607d3b0bc6ab9b04d417d1f7035606723190d964490041f9bcf2fdaa
---

# [GameObject](GameObject.md).FindGameObjectsWithTag

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public static GameObject[] FindGameObjectsWithTag(string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | The name of the tag to search for `GameObjects` by. |

### Description

Retrieves an array of all active GameObjects tagged with the specified tag. Returns an empty array if no GameObjects have the tag.

Tags must be declared in the tag manager before using them. A `UnityException` will be thrown if the tag does not exist or if an empty string or `null` is supplied as the `tag` parameter.

```csharp
// Instantiates respawnPrefab at the location
// of all GameObjects tagged "Respawn".

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject respawnPrefab;
    public GameObject[] respawns;
    void Start()
    {
        if (respawns == null)
            respawns = GameObject.FindGameObjectsWithTag("Respawn");

        foreach (GameObject respawn in respawns)
        {
            Instantiate(respawnPrefab, respawn.transform.position, respawn.transform.rotation);
        }
    }
}
```

Another example:

```csharp
// Find the name of the closest enemy

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject FindClosestEnemy()
    {
        GameObject[] gos;
        gos = GameObject.FindGameObjectsWithTag("Enemy");
        GameObject closest = null;
        float distance = Mathf.Infinity;
        Vector3 position = transform.position;
        foreach (GameObject go in gos)
        {
            Vector3 diff = go.transform.position - position;
            float curDistance = diff.sqrMagnitude;
            if (curDistance < distance)
            {
                closest = go;
                distance = curDistance;
            }
        }
        return closest;
    }
}
```

Another example, testing for empty array:

```csharp
using UnityEngine;

// Search for GameObjects with a tag that is not used

public class Example : MonoBehaviour
{
    void Start()
    {
        GameObject[] gameObjects;
        gameObjects = GameObject.FindGameObjectsWithTag("Enemy");

        if (gameObjects.Length == 0)
        {
            Debug.Log("No GameObjects are tagged with 'Enemy'");
        }
    }
}
```
