import {
  Modal,
  Button,
  Textarea,
  LoadingOverlay,
  useMantineTheme,
} from "@mantine/core";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { useState, useEffect } from "react";
import subtitlesApi from "@/apis/raw/subtitles";

interface Props {
  opened: boolean;
  onClose: () => void;
  subtitlePath: string;
}

const SubtitleEditorModal = ({ opened, onClose, subtitlePath }: Props) => {
  const [content, setContent] = useState("");
  const queryClient = useQueryClient();
  const theme = useMantineTheme();

  const { data, isLoading } = useQuery({
    queryKey: ["subtitleContent", subtitlePath],
    queryFn: () =>
      subtitlesApi.get<{ content: string }>(`/content`, {
        subtitlesPath: subtitlePath,
      }),
    enabled: opened,
  });

  useEffect(() => {
    if (data) {
      setContent(data.content);
    }
  }, [data]);

  const mutation = useMutation({
    mutationFn: (newContent: string) =>
      subtitlesApi.post("/content", {
        subtitlesPath: subtitlePath,
        content: newContent,
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["subtitleContent", subtitlePath],
      });
      onClose();
    },
  });

  const handleSave = () => {
    mutation.mutate(content);
  };

  return (
    <Modal
      opened={opened}
      onClose={onClose}
      title="Edit Subtitle"
      size="lg"
      overlayProps={{
        opacity: 0.55,
        blur: 3,
      }}
    >
      <LoadingOverlay visible={isLoading} />
      <Textarea
        placeholder="Subtitle content"
        value={content}
        onChange={(event) => setContent(event.currentTarget.value)}
        minRows={15}
      />
      <Button
        onClick={handleSave}
        style={{ marginTop: "1rem" }}
        disabled={mutation.isPending}
      >
        {mutation.isPending ? "Saving..." : "Save"}
      </Button>
    </Modal>
  );
};

export default SubtitleEditorModal;
