# Caramel Digital Studio payment methods launch guidelines

**Status:** Approved V5 launch direction for agent work. V5 public payment is Wise-led with Google Pay only where the owner’s Wise route presents it.

## Launch decision

The V5 consultation and website flow uses owner-confirmed Wise instructions. Google Pay is available only within the owner’s current Wise route where Wise presents it. Do not substitute Stripe, Stripe Link, PayPal, generic card checkout or another default provider.

The owner asks for country, currency and quote reference, then sends the matching private Wise instructions. The public site never publishes receiving identifiers or private links.

## Core payment methods

### Wise

Offer Wise for deposits, balances, consultations and Care Plans. Depending on the owner’s Wise setup and the client’s location, the private method may include a Wise payment link, payment request, Wise account route, Wise email search, Wisetag or QR code. Google Pay may appear inside that Wise route where enabled.

Wise payment links can support a single-use or reusable request, an amount, a currency, a service description, and payment methods enabled in the owner’s account. The agent checks the current Wise account before sending a method to a client.

Never invent or publish a Wise referral URL. If an onboarding link is ever approved, Lily supplies it privately for that specific use.

## Europe and US route notes

Wise remains the primary international route. Agents can record the following Wise capabilities for owner review:

- Europe: EUR Wise route where available in the owner’s account.
- United States: USD Wise route where available in the owner’s account.
- International: Wise payment link, request, account route, Wisetag, QR or Google Pay where available.
- Other methods: do not add to V5 without a new explicit owner decision.

The agent presents options rather than promising every method for every client. The owner checks current Wise eligibility, receiving currencies, fees, and account capabilities before publication.

## Client-choice sequence

1. Ask for the client’s country.
2. Ask which available method they prefer.
3. Present the relevant options.
4. Send the selected method’s private instructions.
5. Match the payment reference to the consultation.
6. Check receipt in the owner’s private payment channel.
7. Confirm the appointment after receipt verification.
8. Send Calendar, Meet, and preparation details.

## Privacy and records

Keep bank details, payment links, Wise identifiers, Wisetag links, QR codes, access credentials, referral URLs, and private account information out of public source, GitHub Issues, and general handover files. Store them in the owner’s approved private record.

## References

[1]: https://wise.com/help/articles/4qr3kkvIQlHNiD8BegEB4u/getting-paid-to-your-wise-business-by-payment-link "Wise Business payment links"
[2]: https://wise.com/help/articles/2898124/how-do-i-receive-money-to-my-wise-account-details "Wise receiving methods and account details"
[3]: https://wise.com/help/articles/2827506/how-do-i-receive-money-with-my-usd-account-details "Wise USD receiving details"
[4]: https://wise.com/help/articles/6DtiR7Ugdp7hfoKJHfRfvJ/whats-a-wisetag-and-how-do-i-use-it "Wise Wisetag"
