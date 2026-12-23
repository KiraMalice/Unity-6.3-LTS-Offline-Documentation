---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-signature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-signature.html"
source_sha256: d2902cba5bc8d548dde3a675eb268d55e5a637ac834c531673b4dd6c05e74b4e
---

# Introduction to package signatures

Starting with Unity 6.3, the Package Manager checks for digital package signatures on all tarball packages used in the Unity ecosystem.

**Important**  
All 6.3 builds before `6000.3.5f2` have a known issue where the Package Manager can report packages as invalid, even though they have a valid package signature.  
This issue is fixed in `6000.3.5f2` and later. Update to one of these builds to address the issue.  
For information about this issue in other versions of the Unity Editor, refer to [Unity Discussions](https://discussions.unity.com/t/package-manager-invalid-signatures-issue/1705385).

Package signatures are part of [Unity Core Standards](https://unity.com/core-standards).

A package signature is a cryptographic identifier that helps verify where a package came from and ensures it wasn’t changed after the developer created it. Package signatures make it easier for everyone to confirm a package’s origin and integrity, and spot any unauthorized changes or tampering. The recommended best practice is to sign all packages you create. Taking this simple step helps members of the Unity community feel more confident when using your packages.

Unity checks packages for signatures in these scenarios:

- Unity Package Manager (UPM) packages installed from registries
- UPM packages installed from tarballs
- UPM packages installed by technical name
- UPM packages installed from Asset Store

The Package Manager window shows the status of a package’s signature. If the package has signature issues, the Package Manager window flags that package. The following table explains each status and what you can do to resolve issues.

| **Status icon** | **Contains a signature** | **Signing channel** | **Additional information** | **Recommended action** |
| --- | --- | --- | --- | --- |
| Icon showing signed package | Yes | Official Unity channels or your own organization. | N/A | Package is safe to use in your project. |
| Icon showing package signature FULL | Yes | Public channel or an organization you don’t belong to. | Make sure you understand where the package originates from. | Use these packages only if you’re certain of their source. If possible, try to get added to the organization that signed the package. |
| Icon showing package signature error | Yes, but is invalid. | Various | An invalid signature might indicate that the package has been tampered with, is unsafe, or malicious. | Consider removing this package from your project. |
| Icon showing package signature warning | No | N/A | To protect your project, the recommended best practice is to use only signed packages. | As a package consumer, ask the package owner to publish a version of the package with a signature, then install the signed version. As a package publisher, [sign your package](cus-export.md), then distribute the signed version. |

## Considerations for companies with multiple organizations defined in Unity Cloud

When a company has multiple organizations defined in [Unity Cloud](https://cloud.unity.com/), the Package Manager assigns package signature indicators based on the organization that signed each package. Company members outside that signing organization can still use the package, but they won’t get the same safety signals as those who belong to the signing organization.

To address this uneven experience that members might encounter, create a broader, shared organization and add all relevant members (or groups) to the new organization. Then, use [export](cus-export.md) to re-sign your packages using the new organization. For information about creating organizations, refer to [Create an organization](https://docs.unity.com/en-us/cloud/organizations/create-organization).

## Additional resources

- [Methods for signing packages](upm-sign-methods.md)
- [Package types](upm-package-types.md)
- [Share your package](cus-share.md)
- [Unity Editor command line arguments](EditorCommandLineArguments.md)
