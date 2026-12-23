---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NetworkReachability.ReachableViaLocalAreaNetwork.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NetworkReachability.ReachableViaLocalAreaNetwork.html"
source_sha256: 158c1573ef3dffa922491fa06ea2480b9b2dbb769b3e51510ea178f3bc4dec3a
---

# [NetworkReachability](NetworkReachability.md).ReachableViaLocalAreaNetwork

## Declaration

```csharp

```

### Description

Network is reachable via WiFi or cable.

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
