---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NetworkReachability.NotReachable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NetworkReachability.NotReachable.html"
source_sha256: 5dba6ddfa246f41ada11aa0bafc49c79a0d5c821bfb2c12f25cae6dde7a4ed03
---

# [NetworkReachability](NetworkReachability.md).NotReachable

## Declaration

```csharp

```

### Description

Network is not reachable.

```csharp
//Attach this script to a GameObject
//This script checks the device’s ability to reach the internet and outputs it to the console window

using UnityEngine;

public class Example : MonoBehaviour
{
    string m_ReachabilityText;

    void Update()
    {
//Output the network reachability to the console window
        Debug.Log("Internet : " + m_ReachabilityText);
        //Check if the device cannot reach the internet
        if (Application.internetReachability == NetworkReachability.NotReachable)
        {
            //Change the Text
            m_ReachabilityText = "Not Reachable.";
        }
        //Check if the device can reach the internet via a carrier data network
        else if (Application.internetReachability == NetworkReachability.ReachableViaCarrierDataNetwork)
        {
            m_ReachabilityText = "Reachable via carrier data network.";
        }
        //Check if the device can reach the internet via a LAN
        else if (Application.internetReachability == NetworkReachability.ReachableViaLocalAreaNetwork)
        {
            m_ReachabilityText = "Reachable via Local Area Network.";
        }
    }
}
```
