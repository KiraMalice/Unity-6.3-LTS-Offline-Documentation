---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-sign-api.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-sign-api.html"
source_sha256: 8547f578fec019ad08b5af8cfa76b46c2aca7df8bf4f10829e8dc94031a103d0
---

# Sign a package using the scripting API

Pack and sign your Unity Package Manager (UPM) package so it’s ready for distribution and compatible with Unity’s package signature ecosystem.

If you use the scripting API to process packages, you can use the `Client.Pack` method to create a [signed package](upm-signature.md). For other methods, refer to [Methods for signing packages](upm-sign-methods.md).

One of `Client.Pack` method’s parameters is the ID of the organization that owns the package.

Follow these steps to get the organization ID and call the `Client.Pack` method:

1. Go to the [Unity Cloud Dashboard](https://cloud.unity.com/account/my-organizations) and select the organization you want to use for signing. For information about selecting or switching organizations, refer to [Switch organization](https://docs.unity.com/en-us/cloud/organizations/switch-organization).

   **Note**: For large projects whose contributors span multiple organizations, be sure to select the wider organization (or company-wide organization). If that organization doesn’t exist yet, refer to [Considerations for companies with multiple organizations](upm-signature.md#multi-org).
2. Copy the **Organization ID** value. Refer to [Identify the organization ID](https://docs.unity.com/en-us/cloud/organizations/identify-organization-id).
3. Make sure you’re signed in to the Unity Editor as a member of the organization from the previous step.
4. Call the [Client.Pack](../ScriptReference/PackageManager.Client.Pack.md) method and include the organization ID that you copied in a previous step.

## Additional resources

- [Introduction to package signatures](upm-signature.md)
- [Package creation](cus-pkg-lp.md)
- [Methods for signing packages](upm-sign-methods.md)
