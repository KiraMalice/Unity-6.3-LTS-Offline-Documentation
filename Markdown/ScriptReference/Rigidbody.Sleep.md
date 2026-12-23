---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.Sleep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.Sleep.html"
source_sha256: ff5198943b0770a519b13d9989492618b9ee2d4c1e85c4741eb02e78693dc152
---

# [Rigidbody](Rigidbody.md).Sleep

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void Sleep();
```

### Description

Forces a rigidbody to sleep until woken up.

A Rigidbody can be put to sleep only if it is not in contact with an awake rigidbody, and if it does not come in contact with any rigidbody during the next simulation step.
A common use is to call this from Awake in order to make a rigidbody sleep at startup.
See the [Rigidbodies Overview](../Manual/RigidbodiesOverview.md) in the manual for more information about Rigidbody sleeping.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    private float fallTime;
    private Rigidbody rbGO;
    private bool sleeping;

    void Start()
    {
        rbGO = gameObject.AddComponent<Rigidbody>();
        rbGO.mass = 10.0f;
        Physics.gravity = new Vector3(0, -2.0f, 0);
        sleeping = false;
        fallTime = 0.0f;
    }

    void Update()
    {
        if (fallTime > 1.0f)
        {
            if (sleeping)
            {
                rbGO.WakeUp();
                Debug.Log("wakeup");
            }
            else
            {
                rbGO.Sleep();
                Debug.Log("sleep");
            }

            sleeping = !sleeping;

            fallTime = 0.0f;
        }

        fallTime += Time.deltaTime;
    }
}
```
