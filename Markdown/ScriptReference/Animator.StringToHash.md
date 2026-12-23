---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.StringToHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.StringToHash.html"
source_sha256: 3a89652c1418d19f204b7128745fd9bfe85bbe65318669ccc839f83d8bc7b94a
---

# [Animator](Animator.md).StringToHash

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public static int StringToHash(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The string to convert to an id. |

### Returns

**int**
The hash of the input string.

### Description

Generates a parameter id from a string.

This method uses CRC32 to generate an id from a string. Use a generated id to optimize assigning and retrieving parameters. A generated id is valid as long as the input string doesn't change. This means that a generated id persists between sessions and can be used for networking.

```csharp
using UnityEngine;

// Press the space key in Play Mode to switch to the Bounce state.

[RequireComponent(typeof(Animator))]
public class AnimatorPlayExample : MonoBehaviour
{
    // The Animator component on the GameObject this script is attached to.
    Animator m_Animator;

    // Cache the hash of the bounce state.
    int m_BounceStateHash;

    void Start()
    {
        m_Animator = GetComponent<Animator>();
        m_BounceStateHash = Animator.StringToHash("Base Layer.Bounce");
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            // Play Bounce but start at a quarter of the way through
            m_Animator.Play(m_BounceStateHash, 0, 0.25f);
        }
    }
}
```
