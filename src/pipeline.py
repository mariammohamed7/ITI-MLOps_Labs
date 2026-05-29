import hydra
from omegaconf import DictConfig

from data_loader import load_data
from train import train_model

@hydra.main(config_path="../config", config_name="config")
def run(cfg: DictConfig):

    df = load_data(cfg.data.path)
    model = train_model(df, cfg)

    print("Model trained!")
    print(cfg)

if __name__ == "__main__":
    run()