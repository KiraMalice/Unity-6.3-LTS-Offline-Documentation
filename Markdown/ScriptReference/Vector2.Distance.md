---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Distance.html"
source_sha256: 4934a971cb10494ea6020585f18186788ef23046ee961ccc24b99fef6711e2a7
---

# [Vector2](Vector2.md).Distance

## Declaration

```csharp
public static float Distance(Vector2 a,
Vector2 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | First position to compare distance from. |
| b | Second position to compare distance from. |

### Returns

**float**
The distance between the two positions, as an absolute (positive) value.

### Description

Returns the distance between `a` and `b`.

The distance between two `Vector` objects is calculated as the magnitude of the `Vector` resulting from vectorA − vectorB.
VectorB − vectorA gives the same result.
In other words, `Vector2.Distance(a,b)` is the same as `(a-b).magnitude`.  
  
You usually use this method is to find the distance between two entities.  
  
For example, here an enemy will attack the player if they get within a certain range. The script below should be attached to an enemy `GameObject`.

```csharp
using UnityEngine;

public class DistanceExample_enemy : MonoBehaviour
{
    // Add a reference to the player, which is set in the Inspector window
    public GameObject player;

    // Set the distance at which the enemy attacks
    public float attackDistanceThreshold = 2f;

    void Update()
    {
        // Take the position of the player, and the position of this GameObject
        Vector2 playerPosition = player.transform.position;
        Vector2 myPosition = transform.position;

        // Use Vector2.Distance to obtain the distance between the player position and this GameObject's position
        float distance = Vector2.Distance(myPosition, playerPosition);

        // Check if the player is close enough
        if(distance < attackDistanceThreshold)
        {
            Attack(player);
        }
    }

    void Attack(GameObject target)
    {
        // Insert the attack logic here
        Debug.Log($"{name} attacks {target.name}");
    }
}
```
