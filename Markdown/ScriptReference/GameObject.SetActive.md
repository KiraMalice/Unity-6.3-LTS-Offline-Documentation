---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.SetActive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.SetActive.html"
source_sha256: 66d1839dbafb9851a88f699fb7db62fac4674b367c07d45fb567db789b3febae
---

# [GameObject](GameObject.md).SetActive

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public void SetActive(bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The active state to set, where `true` sets the GameObject to active and `false` sets it to inactive. |

### Description

Activates or deactivates the GameObject locally, according to the value of the supplied parameter.

`SetActive` only sets the local state of the GameObject, represented by the value of [GameObject.activeSelf](GameObject-activeSelf.md). Changing the value of [GameObject.activeSelf](GameObject-activeSelf.md) has no effect on the value of [GameObject.activeInHierarchy](GameObject-activeInHierarchy.md) if `activeInHierarchy` is `false` because of an inactive parent object.  
  
Deactivating a GameObject disables each component, including attached renderers, colliders, rigidbodies, and scripts. For example, Unity will no longer call [MonoBehaviour.Update](MonoBehaviour.Update.md) on a script attached to a deactivated GameObject. Deactivating a GameObject also stops all coroutines attached to it.  
  
**Note:** If the call to `SetActive` changes the value of [GameObject.activeInHierarchy](GameObject-activeInHierarchy.md), this triggers [MonoBehaviour.OnEnable](MonoBehaviour.OnEnable.md) or [MonoBehaviour.OnDisable](MonoBehaviour.OnDisable.md) on all attached MonoBehaviour scripts.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    private GameObject[] cubes = new GameObject[10];
    public float timer, interval = 2f;

    void Start()
    {
        Vector3 pos = new Vector3(-5, 0, 0);

        for (int i = 0; i < 10; i++)
        {
            cubes[i] = GameObject.CreatePrimitive(PrimitiveType.Cube);
            cubes[i].transform.position = pos;
            cubes[i].name = "Cube_" + i;
            pos.x++;
        }
    }

    void Update()
    {
        timer += Time.deltaTime;
        if (timer >= interval)
        {
            for (int i = 0; i < 10; i++)
            {
                int randomValue = Random.Range(0, 2);
                if (randomValue == 0)
                {
                    cubes[i].SetActive(false);
                }
                else  cubes[i].SetActive(true);
            }
            timer = 0;
        }
    }
}
```

Additional resources: [GameObject.activeSelf](GameObject-activeSelf.md), [GameObject.SetGameObjectsActive](GameObject.SetGameObjectsActive.md)
