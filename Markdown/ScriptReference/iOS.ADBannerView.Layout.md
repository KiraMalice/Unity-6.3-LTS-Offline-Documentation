---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.ADBannerView.Layout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.ADBannerView.Layout.html"
source_sha256: e1923dc057a721a777ed5eb35f0192a4353d610eaf4a39f06c3bbdf8dd70aeeb
---

**Removed**

# Layout

enumeration

## Declaration

```csharp
Obsolete
```

### Description

Specifies how banner should be layed out on screen.

Please note that Traditional Banner and Rect Banner (introduced in ios6) use different enum values.
If you use "wrong" enum value for current ad type:
for Traditional Banner Top\* and Center\* will be considered Top, and Bottom\* will be considered Bottom\*
for Rect Banner Top will be considered TopLeft and Bottom - BottomLeft.
