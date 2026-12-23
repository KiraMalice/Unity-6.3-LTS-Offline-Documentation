---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.PingPong.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.PingPong.html"
source_sha256: 7a9747fd32b05455945c919d33d3454903b4f8ce2b7e5875076e40ee6f5f7210
---

# [Mathf](Mathf.md).PingPong

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float PingPong(float t,
float length);
```

### Description

PingPong returns a value that increments and decrements between zero and the length. It follows the triangle wave formula where the bottom is set to zero and the peak is set to `length`.

PingPong requires the value `t` to be a self-incrementing value. For example, Time.time and Time.unscaledTime.  
  
The example below shows a simple use case with the light intensity going from 0 to 8 to 0 continuously.

```csharp
using UnityEngine;

public class PingPongExample : MonoBehaviour
{
    Light myLight;

    void Start()
    {
        myLight = GetComponent<Light>();
    }

    void Update()
    {
        myLight.intensity = Mathf.PingPong(Time.time, 8);
    }
}
```

The example below shows some outputs as example.

```csharp
using UnityEngine;

public class OutputExample : MonoBehaviour
{
    void Start()
    {
        // Prints 2
        Debug.Log(Mathf.PingPong(2, 5));

        // Prints 3
        Debug.Log(Mathf.PingPong(7, 5));
 
        // Prints 1
        Debug.Log(Mathf.PingPong(11, 5));
    }
}
```
