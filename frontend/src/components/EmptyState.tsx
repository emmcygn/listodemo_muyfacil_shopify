import React from "react";
import { EmptyMessage } from "@openai/apps-sdk-ui/components/EmptyMessage";

interface EmptyStateProps {
  message: string;
}

export function EmptyState({ message }: EmptyStateProps) {
  return (
    <div className="flex justify-center items-center p-8">
      <EmptyMessage>{message}</EmptyMessage>
    </div>
  );
}
