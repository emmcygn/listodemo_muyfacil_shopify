import { ButtonLink } from "@openai/apps-sdk-ui/components/Button";

export function CheckoutCTA({ checkoutUrl }: any) {
  return (
    <div className="space-y-2">
      <p className="font-bold">Ready to complete your purchase?</p>
      
      <ButtonLink
        href={checkoutUrl}
        target="_blank"
        size="lg"
      >
        Complete checkout
      </ButtonLink>
    </div>
  );
}
