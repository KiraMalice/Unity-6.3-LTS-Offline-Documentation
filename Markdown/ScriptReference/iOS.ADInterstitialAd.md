---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.ADInterstitialAd.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.ADInterstitialAd.html"
source_sha256: 92bdb4ceb564697b5acf9ae0db029d1f1b53592d3675c0f2c2f072e292abe2c0
---

**Removed**

# ADInterstitialAd

class in
UnityEngine.iOS

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp
Obsolete
```

### Description

ADInterstitialAd is a wrapper around the ADInterstitialAd class found in the Apple iAd framework and is only available on iPad.

It provides full-screen advertisements that your iPad application can display to the user.

Please note that this class is a thin wrapper around the iOS native iAD class, so care should be taken when creating/destroying instances of it frequently. If you need to show ads frequently, instead of constantly destroying and recreating the object you should manually call ReloadAd, or create an auto-reloading ADInterstitialAd.  
  
 iOS.ADInterstitialAd class is obsolete. Apple iAD service discontinued.
