---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.WakeUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.WakeUp.html"
source_sha256: 99de4058a4f7ce2e23d0fc0378e928eb52f93ad04f479fe76545044d3f061778
---

# [Rigidbody](Rigidbody.md).WakeUp

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void WakeUp();
```

### Description

Forces a rigidbody to wake up.

For more information about [Rigidbody](Rigidbody.md) sleeping, refer to the [Rigidbody overview](../Manual/RigidbodiesOverview.md).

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
