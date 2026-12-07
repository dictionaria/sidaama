import pathlib

from pydictionaria.preprocess_lib import marker_fallback_sense
from pydictionaria.dataset import Dataset as BaseDataset


def preprocess(entry):
    return marker_fallback_sense(entry, 'de', 'g_en')


class Dataset(BaseDataset):
    dir = pathlib.Path(__file__).parent
    id = "sidaama"

    def cmd_makecldf(self, args):
        with self.cldf_log() as cldf_log:
            tables = self.process_sfm(self.get_sfm(preprocessor=preprocess), cldf_log)

            self.make_schema(args.writer.cldf, tables)

            tables.ensure_required_columns(args.writer.cldf, cldf_log)
            tables.remove_senseless_entries(cldf_log)

        self.add_properties(args.writer.cldf)

        args.writer.objects['LanguageTable'] = [self.md.language_row()]
        tables.write(args.writer)
