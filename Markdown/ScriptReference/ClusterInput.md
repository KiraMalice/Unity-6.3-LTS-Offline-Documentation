---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClusterInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClusterInput.html"
source_sha256: d01a9b1a0dadb82f6665fb7807e8809f304e95fa14a1748f48e73f9b2ac83ff6
---

**Method group is Obsolete**

# ClusterInput

class in
UnityEngine

## Declaration

```csharp
Obsolete
```

### Description

Interface for reading and writing inputs in a Unity Cluster.

ClusterInput provides access to VRPN devices by connecting to a VRPN server. It also provides access to writeable inputs. All inputs managed by ClusterInput will be replicated to the rest of the connected slaves in the cluster. Using ClusterInput is much like using the traditional Input system in Unity.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        // Buttons and Axis provide a single value.
        bool buttonValue = ClusterInput.GetButton("button1");
        float axisValue = ClusterInput.GetAxis("axis1");

        // A tracker provides 2 values, rotation and position.
        Vector3 position = ClusterInput.GetTrackerPosition("tracker1");
        Quaternion rotation = ClusterInput.GetTrackerRotation("tracker1");

        if (ClusterNetwork.isMasterOfCluster)
        {
            float axisValueCustom = MyCustomDevicePlugin.GetValue("myaxis");
            ClusterInput.SetAxis("customAxis", axisValueCustom);
        }
    }
}
```
