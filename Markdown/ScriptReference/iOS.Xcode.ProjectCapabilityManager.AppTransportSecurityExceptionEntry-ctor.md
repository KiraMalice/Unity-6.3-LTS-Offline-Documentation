---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.ProjectCapabilityManager.AppTransportSecurityExceptionEntry-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.ProjectCapabilityManager.AppTransportSecurityExceptionEntry-ctor.html"
source_sha256: a7bb9f1da68021ad0806a1a73ac51ee24ac2c9008abe3e68c15b31cc393d607f
---

# ProjectCapabilityManager.AppTransportSecurityExceptionEntry Constructor

## Declaration

```csharp
public ProjectCapabilityManager.AppTransportSecurityExceptionEntry(string domain,
bool enableIncludesSubdomains,
bool enableExceptionAllowsInsecureHTTPLoads,
string exceptionMinimumTLSVersion,
bool enableExceptionRequiresForwardSecrecy);
```

### Parameters

| Parameter | Description |
| --- | --- |
| domain | Sets the domain entry name. |
| enableIncludesSubdomains | Set as true to enable the [NSIncludesSubdomains](https://developer.apple.com/documentation/bundleresources/information_property_list/nsincludessubdomains) key. |
| enableExceptionAllowsInsecureHTTPLoads | Set as true to enable the [NSExceptionAllowsInsecureHTTPLoads](https://developer.apple.com/documentation/bundleresources/information_property_list/nsexceptionallowsinsecurehttploads) key. |
| exceptionMinimumTLSVersion | Sets the [NSExceptionMinimumTLSVersion](https://developer.apple.com/documentation/bundleresources/information_property_list/nsexceptionminimumtlsversion) for domain. |
| enableExceptionRequiresForwardSecrecy | Set as true to enable the [NSExceptionRequiresForwardSecrecy](https://developer.apple.com/documentation/bundleresources/information_property_list/nsexceptionrequiresforwardsecrecy) key. |

### Description

Represents which properties in the Info.plist are enabled for the domain entry.
