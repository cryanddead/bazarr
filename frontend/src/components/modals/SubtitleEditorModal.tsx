import { FunctionComponent, useEffect, useState } from "react";
import { Button, Group, LoadingOverlay, Textarea } from "@mantine/core";
import { showNotification } from "@mantine/notifications";

import { useSubtitleContent, useUpdateSubtitleContent } from "@/apis/hooks";
import { withModal } from "@/modules/modals";
import { notification } from "@/modules/task";

interface SubtitleEditorViewProps {
  innerProps: {
    path: string;
  };
  context: {
    closeModal: () => void;
  };
}

const SubtitleEditorView: FunctionComponent<SubtitleEditorViewProps> = ({
  innerProps,
  context,
}) => {
  const { path } = innerProps;
  const [content, setContent] = useState("");

  const { data, isLoading, error } = useSubtitleContent(path);

  const updateMutation = useUpdateSubtitleContent();

  useEffect(() => {
    if (error) {
      showNotification(
        notification.error("Failed to load subtitle", (error as Error).message),
      );
      context.closeModal();
    }
  }, [context, error]);

  useEffect(() => {
    if (data) {
      setContent(data.data);
    }
  }, [data]);

  const handleSave = () => {
    updateMutation.mutate(
      { path, content },
      {
        onSuccess: () => {
          showNotification(notification.success("Subtitle saved successfully"));
          context.closeModal();
        },
        onError: (err: Error) => {
          showNotification(
            notification.error("Failed to save subtitle", err.message),
          );
        },
      },
    );
  };

  return (
    <>
      <LoadingOverlay visible={isLoading} />
      <Textarea
        value={content}
        onChange={(event) => setContent(event.currentTarget.value)}
        autosize
        minRows={20}
        disabled={isLoading || updateMutation.isLoading}
      />
      <Group mt="md" position="right">
        <Button
          variant="default"
          onClick={() => context.closeModal()}
          disabled={updateMutation.isLoading}
        >
          Close
        </Button>
        <Button onClick={handleSave} loading={updateMutation.isLoading}>
          Save
        </Button>
      </Group>
    </>
  );
};

export const SubtitleEditorModal = withModal(
  SubtitleEditorView,
  "subtitle-editor",
  {
    size: "xl",
    title: "Subtitle Editor",
  },
);
