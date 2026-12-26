from trytond.model import fields
from trytond.pool import PoolMeta
from trytond.pyson import Bool, Eval

from .editor import get_editor_url, is_editable_filename


class Attachment(metaclass=PoolMeta):
    __name__ = 'ir.attachment'

    office_url = fields.Function(
        fields.Char('Open', states={
                'invisible': ~Bool(Eval('office_url')),
                }),
        'get_office_url')

    @classmethod
    def __setup__(cls):
        super().__setup__()
        if 'open' in cls._buttons:
            button = cls._buttons['open']
            button['invisible'] &= ~Bool(Eval('office_url'))
            button['depends'].append('office_url')

    @classmethod
    def get_office_url(cls, attachments, name):
        return {
            attachment.id: (
                get_editor_url(cls.__name__, attachment.id, 'data',
                    attachment.name)
                if attachment.type == 'data'
                and is_editable_filename(attachment.name) else None)
            for attachment in attachments}

    def open_document(self):
        if self.document_mimetype:
            return super().open_document()
        if self.office_url:
            return {'type': 'ir.action.url', 'url': self.office_url}
