---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NetworkReachability.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NetworkReachability.html"
source_sha256: c41964066c825ddaa6d6bf9036032fd3fb6aee91e10132f8432da2b846cbebca
---

# NetworkReachability

enumeration

## Declaration

```csharp

```

### Description

Describes network reachability options.

Describes which options are available for connecting to the Internet on the device if there are any.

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

### Properties

| Property | Description |
| --- | --- |
| [NotReachable](NetworkReachability.NotReachable.md) | Network is not reachable. |
| [ReachableViaCarrierDataNetwork](NetworkReachability.ReachableViaCarrierDataNetwork.md) | Network is reachable via carrier data network. |
| [ReachableViaLocalAreaNetwork](NetworkReachability.ReachableViaLocalAreaNetwork.md) | Network is reachable via WiFi or cable. |
